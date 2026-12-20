"""Gawin ang models/realesr-general-x4v3.onnx mula sa .pth ng Real-ESRGAN (walang torch na kailangan).

Gamit: python3 python/esrgan_onnx.py realesr-general-x4v3.pth models/realesr-general-x4v3.onnx
Ang .pth: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth
"""
import pickle, zipfile, sys, numpy as np, onnx
from onnx import helper, TensorProto, numpy_helper
pth, out = sys.argv[1], sys.argv[2]
z = zipfile.ZipFile(pth); root = z.namelist()[0].split('/')[0]
class Storage:
    def __init__(s, dtype, key): s.dtype, s.key = dtype, key
def rebuild(storage, offset, size, stride, *a):
    buf = np.frombuffer(z.read(f'{root}/data/{storage.key}'), dtype=storage.dtype)
    n = int(np.prod(size)) if size else 1
    return np.lib.stride_tricks.as_strided(buf[offset:], shape=size, strides=[s*buf.itemsize for s in stride]).copy() if size else buf[offset:offset+1].copy()
class U(pickle.Unpickler):
    def find_class(s, mod, name):
        if name == '_rebuild_tensor_v2': return rebuild
        if name == 'FloatStorage': return np.float32
        if name == 'HalfStorage': return np.float16
        if mod == 'collections' and name == 'OrderedDict':
            import collections; return collections.OrderedDict
        raise RuntimeError((mod, name))
    def persistent_load(s, pid):
        _, cls, key, loc, n = pid; return Storage(cls, key)
sd = U(z.open(f'{root}/data.pkl')).load()
sd = sd.get('params', sd.get('params_ema', sd))
keys = sorted({int(k.split('.')[1]) for k in sd}); print(len(keys), 'layers')
nodes, inits = [], []; cur = 'x'
for i in keys:
    w = sd[f'body.{i}.weight'].astype(np.float32)
    inits.append(numpy_helper.from_array(w, f'w{i}'))
    if w.ndim == 4:
        inits.append(numpy_helper.from_array(sd[f'body.{i}.bias'].astype(np.float32), f'b{i}'))
        nodes.append(helper.make_node('Conv', [cur, f'w{i}', f'b{i}'], [f'c{i}'], pads=[1,1,1,1])); cur = f'c{i}'
    else:
        inits[-1] = numpy_helper.from_array(w.reshape(-1,1,1), f'w{i}')
        nodes.append(helper.make_node('PRelu', [cur, f'w{i}'], [f'p{i}'])); cur = f'p{i}'
nodes.append(helper.make_node('DepthToSpace', [cur], ['ps'], blocksize=4, mode='CRD'))
inits.append(numpy_helper.from_array(np.array([1,1,4,4], np.float32), 'sc'))
nodes.append(helper.make_node('Resize', ['x', '', 'sc'], ['up'], mode='nearest'))
nodes.append(helper.make_node('Add', ['ps', 'up'], ['y']))
g = helper.make_graph(nodes, 'srvgg', [helper.make_tensor_value_info('x', TensorProto.FLOAT, [1,3,'h','w'])],
                      [helper.make_tensor_value_info('y', TensorProto.FLOAT, [1,3,'H','W'])], inits)
m = helper.make_model(g, opset_imports=[helper.make_opsetid('', 13)]); m.ir_version = 8
onnx.checker.check_model(m); onnx.save(m, out); print('saved', out)
