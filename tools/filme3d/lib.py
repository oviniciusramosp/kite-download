# Peças do filme em 3D do Savanna: materiais, formas, cenário (a savana) e o render de cada cena no Blender (bpy).
# Cada cena descreve onde tudo está no tempo t; o `Cena.render` grava isso em quadros-chave e renderiza no Cycles.
# As telas saem transparentes no PNG: quem põe a interface real do Savanna e os títulos é o compor.js.
import bpy, bmesh, math, os, re, sys, json, random, time
from mathutils import Vector, Matrix, Euler
from bpy_extras.object_utils import world_to_camera_view

AQUI = os.path.dirname(os.path.abspath(__file__))
FPS = 24
C = bpy.context


# ---------- tempo ----------
def lim(x, a=0.0, b=1.0): return max(a, min(b, x))
def rampa(t, a, b): return lim((t - a) / (b - a)) if b > a else float(t >= a)
def suave(x): x = lim(x); return x * x * (3 - 2 * x)
def sai(x, p=4): return 1 - (1 - lim(x)) ** p
def entra(x, p=3): return lim(x) ** p
def ioq(x): x = lim(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def mola(t, a=0.0, f=2.1, d=5.5):
    """0 antes de a, depois 1 passando um pouco do ponto, como uma mola."""
    t -= a
    if t <= 0: return 0.0
    return 1 - math.exp(-d * t) * (math.cos(2 * math.pi * f * t) + d / (2 * math.pi * f) * math.sin(2 * math.pi * f * t))
def mix(a, b, x):
    if isinstance(a, (tuple, list, Vector)): return tuple(p + (q - p) * x for p, q in zip(a, b))
    return a + (b - a) * x


# ---------- cor e material ----------
def cor(h):
    h = h.lstrip('#'); v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in v)

_mats = {}
def plastico(h, rugoso=.28, verniz=.5, metal=0.0, brilho=0.0, macio=0.0):
    k = ('p', h, rugoso, verniz, metal, brilho, macio)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new('p' + h); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; I = b.inputs; c = (*cor(h), 1)
    I['Base Color'].default_value = c; I['Roughness'].default_value = rugoso; I['Metallic'].default_value = metal
    I['Coat Weight'].default_value = verniz; I['Coat Roughness'].default_value = .06
    if macio: I['Sheen Weight'].default_value = macio; I['Sheen Roughness'].default_value = .4
    if brilho: I['Emission Color'].default_value = c; I['Emission Strength'].default_value = brilho
    _mats[k] = m; return m

def vidro(h='#ffffff', rugoso=.04, ior=1.33, forca=1.0):
    k = ('v', h, rugoso, ior, forca)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new('v' + h); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links
    b = N['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = (*cor(h), 1); I['Roughness'].default_value = rugoso; I['IOR'].default_value = ior
    I['Transmission Weight'].default_value = forca
    # A sombra do vidro é clara: sem isto o Cycles sem cáusticas deixa um borrão preto.
    lp = N.new('ShaderNodeLightPath'); tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader')
    tr.inputs[0].default_value = (*mix(cor(h), (1, 1, 1), .5), 1)
    L.new(lp.outputs['Is Shadow Ray'], mx.inputs[0]); L.new(b.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], N['Material Output'].inputs[0])
    _mats[k] = m; return m

def luz_mat(h, forca=3.0):
    m = bpy.data.materials.new('l' + h); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links
    e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*cor(h), 1); e.inputs[1].default_value = forca
    L.new(e.outputs[0], N['Material Output'].inputs[0]); return m

def tela_mat(img=None, h='#ffffff', forca=.9, buraco=True):
    """Some para a câmera (a interface entra na montagem), mas ilumina e reflete como uma tela acesa."""
    m = bpy.data.materials.new('tela'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links
    e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*cor(h), 1); e.inputs[1].default_value = forca
    if img:
        tx = N.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(img); L.new(tx.outputs[0], e.inputs[0])
    if not buraco: L.new(e.outputs[0], N['Material Output'].inputs[0]); return m
    ho = N.new('ShaderNodeHoldout'); lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixShader')
    L.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); L.new(e.outputs[0], mx.inputs[1]); L.new(ho.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], N['Material Output'].inputs[0]); return m

def img_mat(arq, base='#ffffff', rugoso=.3):
    """Plástico com uma figura (favicon) por cima, com a transparência dela."""
    m = bpy.data.materials.new('img'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links
    b = N['Principled BSDF']; tx = N.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(arq); tx.extension = 'CLIP'
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*cor(base), 1)
    L.new(tx.outputs[1], mx.inputs[0]); L.new(tx.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rugoso; b.inputs['Coat Weight'].default_value = .4; return m


# ---------- formas ----------
def _obj(nome, dado, mat=None, pai=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    o = bpy.data.objects.new(nome, dado); C.scene.collection.objects.link(o)
    if mat is not None and dado is not None: dado.materials.append(mat)
    o.location = loc; o.rotation_euler = rot
    if pai: o.parent = pai
    return o

def vazio(pai=None, loc=(0, 0, 0), rot=(0, 0, 0)): return _obj('vazio', None, None, pai, loc, rot)

def _malha(bm, nome, mat, pai, loc, rot, liso=True):
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = liso
    return _obj(nome, me, mat, pai, loc, rot)

def caixa(x, y, z, r, mat, pai=None, loc=(0, 0, 0), rot=(0, 0, 0), seg=6):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(x, y, z), verts=bm.verts)
    r = min(r, .499 * min(x, y, z))
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=r, segments=seg, profile=.5, affect='EDGES')
    return _malha(bm, 'caixa', mat, pai, loc, rot)

def esfera(r, mat, pai=None, loc=(0, 0, 0), esc=(1, 1, 1), rot=(0, 0, 0)):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=56, v_segments=28, radius=r)
    bmesh.ops.scale(bm, vec=esc, verts=bm.verts); return _malha(bm, 'esfera', mat, pai, loc, rot)

def torno(perfil, mat, pai=None, loc=(0, 0, 0), rot=(0, 0, 0), n=64):
    """Sólido de revolução em volta de z, de uma lista (raio, z)."""
    vs, fs = [], []
    for r, z in perfil:
        for i in range(n): a = 2 * math.pi * i / n; vs.append((r * math.cos(a), r * math.sin(a), z))
    for j in range(len(perfil) - 1):
        for i in range(n): k = (i + 1) % n; fs.append((j * n + i, j * n + k, (j + 1) * n + k, (j + 1) * n + i))
    me = bpy.data.meshes.new('torno'); me.from_pydata(vs, [], fs)
    for p in me.polygons: p.use_smooth = True
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    return _obj('torno', me, mat, pai, loc, rot)

def cilindro(r, h, bev, mat, pai=None, loc=(0, 0, 0), rot=(0, 0, 0), n=64):
    b = min(bev, r * .999, h / 2 * .999); p = [(0, -h / 2)]
    for i in range(7): a = -math.pi / 2 + i * math.pi / 12; p.append((r - b + b * math.cos(a), -h / 2 + b + b * math.sin(a)))
    for i in range(7): a = i * math.pi / 12; p.append((r - b + b * math.cos(a), h / 2 - b + b * math.sin(a)))
    p.append((0, h / 2)); return torno(p, mat, pai, loc, rot, n)

def rosca(R, r, mat, pai=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    p = [(R + r * math.cos(a), r * math.sin(a)) for a in [2 * math.pi * i / 28 for i in range(29)]]
    return torno(p, mat, pai, loc, rot, 80)

def tubo(pontos, r, mat, pai=None, loc=(0, 0, 0), rot=(0, 0, 0), raios=None, fecha=False):
    cu = bpy.data.curves.new('tubo', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6; cu.use_fill_caps = True
    s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pontos) - 1); s.use_cyclic_u = fecha; s.resolution_u = 16
    for i, p in enumerate(pontos):
        b = s.bezier_points[i]; b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
        if raios: b.radius = raios[i]
    o = _obj('tubo', cu, mat, pai, loc, rot)
    return o

def placa(polis, esp, bev, mat, pai=None, loc=(0, 0, 0), rot=(math.pi / 2, 0, 0), bez=None, seg=5, encolhe=None):
    """Um desenho plano (x, y) com espessura e borda redonda. Por padrão de pé, de frente para a câmera."""
    cu = bpy.data.curves.new('placa', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'
    cu.extrude = max(0, esp / 2 - bev); cu.bevel_depth = bev; cu.bevel_resolution = seg; 
    # Encolher antes de arredondar mantém o tamanho, mas estraga pontas finas: nelas a borda cresce para fora.
    cu.offset = -bev if (encolhe if encolhe is not None else not bez) else 0
    for poly in (polis or []):
        s = cu.splines.new('POLY'); s.points.add(len(poly) - 1); s.use_cyclic_u = True
        for i, (x, y) in enumerate(poly): s.points[i].co = (x, y, 0, 1)
    for bz in (bez or []):
        s = cu.splines.new('BEZIER'); s.bezier_points.add(len(bz) - 1); s.use_cyclic_u = True; s.resolution_u = 10
        for i, (e, p, d) in enumerate(bz):
            b = s.bezier_points[i]; b.handle_left_type = b.handle_right_type = 'FREE'
            b.co = (*p, 0); b.handle_left = (*e, 0); b.handle_right = (*d, 0)
    o = _obj('placa', cu, mat, pai, loc, rot)
    return o

def rret(w, h, r, n=10, cx=0, cy=0):
    p = []
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n); p.append((cx + sx * (w / 2 - r) + r * math.cos(a), cy + sy * (h / 2 - r) + r * math.sin(a)))
    return p

def estrela(n, R, r, arred=0.0, fase=90):
    p = []
    for i in range(2 * n):
        a = math.radians(fase + 180 * i / n); q = R if i % 2 == 0 else r; p.append(Vector((q * math.cos(a), q * math.sin(a))))
    return arredonda(p, arred) if arred else [tuple(v) for v in p]

def arredonda(p, r, n=6):
    """Cantos redondos num polígono, por uma curva quadrática em cada canto."""
    s, m = [], len(p); p = [Vector(v) for v in p]
    for i in range(m):
        a, b, c = p[i - 1], p[i], p[(i + 1) % m]
        d1 = min(r, (a - b).length * .45); d2 = min(r, (c - b).length * .45)
        q0 = b + (a - b).normalized() * d1; q1 = b + (c - b).normalized() * d2
        for k in range(n + 1): u = k / n; s.append(tuple(q0 * (1 - u) ** 2 + b * 2 * u * (1 - u) + q1 * u * u))
    return s

def brilho4(R, pai=None, mat=None, esp=.3, loc=(0, 0, 0), rot=(math.pi / 2, 0, 0)):
    """A estrela de quatro pontas da IA, com lados côncavos."""
    p = []
    for q in range(4):
        for i in range(14):
            u = i / 14; a = u * math.pi / 2; x = abs(math.cos(a)) ** 2.6; y = abs(math.sin(a)) ** 2.6
            x, y = [(x, y), (-y, x), (-x, -y), (y, -x)][q]; p.append((x * R, y * R))
    return placa([p], esp, min(esp * .45, R * .09), mat, pai, loc, rot, encolhe=False)

def junta(objs):
    """Junta as peças (com os pais aplicados) numa malha só, com a origem no centro."""
    C.view_layer.update(); bm = bmesh.new(); mats = []; dg = C.evaluated_depsgraph_get()
    for o in objs:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world)
        idx = {}
        for i, m in enumerate(me.materials):
            if m not in mats: mats.append(m)
            idx[i] = mats.index(m)
        for p in me.polygons: p.material_index = idx.get(p.material_index, 0); p.use_smooth = True
        bm.from_mesh(me)
    me = bpy.data.meshes.new('junta'); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    for o in objs: bpy.data.objects.remove(o)
    return _obj('junta', me)


# ---------- o ícone do Savanna, das mesmas curvas do icon.svg ----------
def _bez(d, k=1 / 256, cx=256, cy=256):
    toks = re.findall(r'[MLHVCZ]|-?[\d.]+', d); sub, P, i, cur = [], [], 0, (0, 0); cmd = None
    f = lambda x, y: ((x - cx) * k, -(y - cy) * k)
    def lin(q):
        nonlocal cur
        a = P[-1]; P[-1] = (a[0], a[1], mix(a[1], q, 1 / 3)); P.append((mix(q, a[1], 1 / 3), q, q)); cur = q
    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]; i += 1
            if cmd == 'Z':
                if math.dist(P[0][1], P[-1][1]) < 1e-4: P[0] = (P[-1][0], P[0][1], P[0][2]); P.pop()
                else:
                    a, b = P[-1], P[0]; P[-1] = (a[0], a[1], mix(a[1], b[1], 1 / 3)); P[0] = (mix(b[1], a[1], 1 / 3), b[1], b[2])
                sub.append(P); P = []
            continue
        if cmd in 'ML':
            q = (float(toks[i]), float(toks[i + 1])); i += 2; raw = q; q = f(*q)
            if cmd == 'M': P = [(q, q, q)]; cmd = 'L'
            else: lin(q)
        elif cmd == 'H': raw = (float(toks[i]), raw[1]); i += 1; lin(f(*raw))
        elif cmd == 'V': raw = (raw[0], float(toks[i])); i += 1; lin(f(*raw))
        elif cmd == 'C':
            v = [float(x) for x in toks[i:i + 6]]; i += 6; a = P[-1]
            P[-1] = (a[0], a[1], f(v[0], v[1])); raw = (v[4], v[5]); q = f(*raw); P.append((f(v[2], v[3]), q, q))
    return sub

def icone(pai=None, esc=1.0, com_placa=True):
    """O ícone em relevo, de frente para -y, com 2 de lado. Volta (raiz, agulha): a agulha gira no próprio y."""
    svg = open(os.path.join(AQUI, '..', '..', 'icon.svg')).read()
    sol, ag = re.findall(r'<path d="([^"]+)"', svg)
    raiz = vazio(pai); raiz.scale = (esc,) * 3
    if com_placa: placa([rret(2, 2, .449, 16)], .34, .07, plastico('#ffffff', .22, .6, brilho=.45), raiz)
    placa(None, .05, .008, plastico('#eec587', .3, .5, brilho=.16), raiz, (0, -.18, 0), bez=_bez(sol), seg=3)
    tic = plastico('#fff4d1', .4, .2)
    for x, y, w, h, a in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" rx="2.48846"(?: transform="rotate\((-?\d+)[^"]*\)")? fill="#fff4d1"', svg):
        x, y, w, h = map(float, (x, y, w, h)); A = math.radians(float(a or 0))
        mx = x + w / 2 * math.cos(A) - h / 2 * math.sin(A); my = y + w / 2 * math.sin(A) + h / 2 * math.cos(A)
        caixa(w / 256, .03, h / 256, .009, tic, raiz, ((mx - 256) / 256, -.222, -(my - 256) / 256), (0, A, 0), 3)
    eixo = vazio(raiz, (0, -.31, 0))
    placa(None, .06, .016, plastico('#594545', .16, 1), eixo, bez=_bez(ag))
    esfera(.082, plastico('#f1ece4', .15, .6, .3), raiz, (0, -.36, 0), (1, .6, 1))
    return raiz, eixo


# ---------- a savana ----------
def ruido(x, y):
    return (math.sin(x * .31 + 1.3) * math.cos(y * .27 - .4) + .5 * math.sin(x * .73 + y * .41 + 2.1) + .25 * math.sin(x * 1.1 - y * .9))

def chao(h, some, longe=34, alto=.0, y0=-14):
    """Duna lisa: plana onde as peças ficam e ondulada ao longe, sumindo na cor `some` do horizonte."""
    n, vs, fs = 120, [], []
    for j in range(n + 1):
        for i in range(n + 1):
            x = (i / n - .5) * 90; y = y0 + (j / n) ** 1.35 * (longe + 26)
            d = suave((math.hypot(x * .55, y) - 6) / 14); vs.append((x, y, d * (.55 * ruido(x, y) + alto)))
    for j in range(n):
        for i in range(n): a = j * (n + 1) + i; fs.append((a, a + 1, a + n + 2, a + n + 1))
    me = bpy.data.meshes.new('chao'); me.from_pydata(vs, [], fs)
    for p in me.polygons: p.use_smooth = True
    m = plastico(h, .55, .12, macio=.3).copy(); nt = m.node_tree; N, L = nt.nodes, nt.links
    g = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeSeparateXYZ'); r = N.new('ShaderNodeMapRange')
    r.interpolation_type = 'SMOOTHSTEP'; r.inputs[1].default_value = 9; r.inputs[2].default_value = longe
    tr = N.new('ShaderNodeEmission'); tr.inputs[0].default_value = (*cor(some), 1); mx = N.new('ShaderNodeMixShader')
    L.new(g.outputs['Position'], s.inputs[0]); L.new(s.outputs[1], r.inputs[0]); L.new(r.outputs[0], mx.inputs[0])
    L.new(N['Principled BSDF'].outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N['Material Output'].inputs[0])
    return _obj('chao', me, m)

def acacia(loc, esc=1.0, copa='#7fae3f', tronco='#7a4a33', sem=0):
    R = random.Random(sem); raiz = vazio(None, loc); raiz.scale = (esc,) * 3
    mt, mc = plastico(tronco, .4, .3), plastico(copa, .32, .5)
    tubo([(0, 0, -.1), (.08, 0, .9), (-.05, 0, 1.7)], .17, mt, raiz, raios=[1.3, .85, .8])
    for k, (x, y, z, s) in enumerate(((-1.15, .1, 2.75, 1.05), (.2, -.1, 3.15, 1.35), (1.35, .2, 2.8, .95))):
        tubo([(-.05, 0, 1.6), (x * .45, y, z * .72), (x, y, z)], .11, mt, raiz, raios=[1.1, .8, .5])
        esfera(s, mc, raiz, (x, y, z + .1), (1.15, 1, .34 + .05 * R.random()))
    return raiz

def nuvem(loc, esc=1.0, h='#ffffff'):
    g = vazio(None, loc); g.scale = (esc,) * 3; m = plastico(h, .6, .1, brilho=.12)
    for x, z, r in ((-1.1, 0, .55), (-.35, .3, .8), (.55, .18, .7), (1.2, -.05, .48)): esfera(r, m, g, (x, 0, z), (1, .8, .8))
    return g


# ---------- cena ----------
class Cena:
    def __init__(s, nome, dur, ceu, solo=None, chave='#ffffff', contra='#ffffff', forca=1.0, mundo=.5, branco=.82, longe=34):
        bpy.ops.wm.read_factory_settings(use_empty=True); _mats.clear()
        s.nome, s.dur, s.anim, s.telas, s.ceu = nome, dur, [], [], ceu
        sc = C.scene; s.sc = sc; sc.render.fps = FPS
        W = bpy.data.worlds.new('w'); sc.world = W; W.use_nodes = True; N, L = W.node_tree.nodes, W.node_tree.links
        tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); rp = N.new('ShaderNodeValToRGB')
        L.new(tc.outputs['Generated'], sp.inputs[0]); L.new(sp.outputs[2], rp.inputs[0]); L.new(rp.outputs[0], N['Background'].inputs[0])
        rp.color_ramp.elements[0].color = (*mix(cor(ceu[-1]), (1, 1, 1), branco), 1); rp.color_ramp.elements[1].color = (*mix(cor(ceu[0]), (1, 1, 1), branco), 1); rp.color_ramp.elements[1].position = .6
        N['Background'].inputs[1].default_value = mundo
        # O que a câmera vê é o degradê do céu, preso ao quadro e na cor exata. O resto só ilumina.
        rc = N.new('ShaderNodeValToRGB'); s2 = N.new('ShaderNodeSeparateXYZ'); bc = N.new('ShaderNodeBackground'); lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixShader')
        L.new(tc.outputs['Window'], s2.inputs[0]); L.new(s2.outputs[1], rc.inputs[0]); L.new(rc.outputs[0], bc.inputs[0])
        e = rc.color_ramp.elements; e[0].position = .42; e[1].position = 1; e[0].color = (*cor(ceu[-1]), 1); e[1].color = (*cor(ceu[0]), 1)
        if len(ceu) > 2: m_ = e.new(.7); m_.color = (*cor(ceu[1]), 1)
        L.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); L.new(N['Background'].outputs[0], mx.inputs[1]); L.new(bc.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N['World Output'].inputs[0])
        if solo: s.solo = chao(solo, ceu[-1], longe)
        s.luz((-6.5, -7, 8.5), 7, 2100 * forca, chave); s.luz((7.5, -3, 5), 4, 420 * forca, contra); s.luz((1, 8, 8), 6, 700 * forca, contra)
        cam = bpy.data.cameras.new('cam'); s.cam = _obj('cam', cam); sc.camera = s.cam; cam.lens = 50; cam.sensor_width = 36
        s.alvo = vazio(); k = s.cam.constraints.new('TRACK_TO'); k.target = s.alvo; k.track_axis = 'TRACK_NEGATIVE_Z'; k.up_axis = 'UP_Y'
        s.camera((0, -14, 3), (0, 0, 2))

    def luz(s, loc, tam, w, h='#ffffff', alvo=(0, 0, 1.5)):
        l = bpy.data.lights.new('a', 'AREA'); l.shape = 'DISK'; l.size = tam; l.energy = w; l.color = mix(cor(h), (1, 1, 1), .5)
        o = _obj('luz', None); bpy.data.objects.remove(o); o = bpy.data.objects.new('luz', l); C.scene.collection.objects.link(o)
        o.location = loc; o.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o

    def camera(s, loc, alvo): s.cam.location = loc; s.alvo.location = alvo

    def janela(s, id_, w, h, img=None, pai=None, corpo='#e9e9ee', esp=.16, r=.13, buraco=True):
        """Uma janela em 3D com w x h de tela. A tela é um buraco, e a montagem põe a interface nele.
        Sem `buraco`, a figura já sai no render (serve quando ela é igual nos dois idiomas)."""
        g = vazio(pai); b = .05
        placa([rret(w + 2 * b, h + 2 * b, r + b, 12)], esp, .045, plastico(corpo, .25, .6), g)
        me = bpy.data.meshes.new('tela'); p = rret(w, h, r, 12); me.from_pydata([(x, 0, y) for x, y in p], [], [tuple(range(len(p)))])
        uv = me.uv_layers.new()
        for l in me.loops: x, y = p[l.vertex_index]; uv.data[l.index].uv = (x / w + .5, y / h + .5)
        t = _obj('tela', me, tela_mat(img, buraco=buraco), g, (0, -esp / 2 - .004, 0))
        if buraco: s.telas.append((id_, t, w, h, r))
        return g

    def move(s, fn, *objs):
        """fn(t) põe os objetos no lugar; objs são os que ela mexe."""
        s.anim.append((fn, objs))

    def _grava(s):
        n = round(s.dur * FPS); sc = s.sc; sc.frame_start, sc.frame_end = 0, n
        objs = [s.cam, s.alvo] + [o for _, os_ in s.anim for o in os_]; objs = list(dict.fromkeys(objs))
        for o in objs: o.rotation_mode = 'XYZ' if o.rotation_mode == 'QUATERNION' else o.rotation_mode
        # Um quadro a mais em cada ponta, para o borrão de movimento.
        val = {o: [] for o in objs}; lens = []
        for f in range(-1, n + 2):
            for fn, _ in s.anim: fn(f / FPS)
            for o in objs: val[o].append((tuple(o.location), tuple(o.rotation_euler), tuple(max(.0001, abs(x)) for x in o.scale)))
            lens.append(s.cam.data.lens)
        for o in objs:
            for j, (cam_, k) in enumerate((('location', 3), ('rotation_euler', 3), ('scale', 3))):
                for ax in range(3):
                    vs = [v[j][ax] for v in val[o]]
                    if max(vs) - min(vs) < 1e-7: continue
                    fc = s._fc(o, cam_, ax); fc.keyframe_points.add(len(vs))
                    fc.keyframe_points.foreach_set('co', [x for i, v in enumerate(vs) for x in (i - 1, v)])
                    for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
                    fc.update()
        s.lens = lens

    def _fc(s, o, path, i):
        o.animation_data_create()
        if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new('a')
        return o.animation_data.action.fcurve_ensure_for_datablock(o, path, index=i)

    def render(s, pasta, quadros=None, larg=1280, amostras=10):
        s._grava(); sc = s.sc; r = sc.render; c = sc.cycles
        r.engine = 'CYCLES'; c.device = 'CPU'; c.samples = amostras; c.use_adaptive_sampling = False
        c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_prefilter = 'FAST'; c.denoising_quality = os.environ.get('OIDN', 'BALANCED')
        c.max_bounces = 7; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 6; c.transparent_max_bounces = 6
        c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.use_animated_seed = False; c.blur_glossy = 1
        r.film_transparent = False; r.use_persistent_data = True; r.use_motion_blur = True; r.motion_blur_shutter = .4
        r.resolution_x = larg; r.resolution_y = larg * 9 // 16; r.resolution_percentage = 100
        r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.compression = 15
        sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.display_settings.display_device = 'sRGB'
        os.makedirs(pasta, exist_ok=True); n = round(s.dur * FPS); s._cantos(pasta, n)
        for f in (quadros if quadros is not None else range(n)):
            arq = os.path.join(pasta, f'{f:04d}.png')
            if quadros is None and os.path.exists(arq) and os.path.getsize(arq) > 1000: continue
            t = time.time(); s.cam.data.lens = s.lens[f + 1]; sc.frame_set(f); r.filepath = arq + '.tmp.png'; bpy.ops.render.render(write_still=True)
            os.replace(arq + '.tmp.png', arq); print('Q', s.nome, f, round(time.time() - t, 1), flush=True)

    def _cantos(s, pasta, n):
        """Onde cada tela cai na imagem, quadro a quadro, em fração da largura e da altura."""
        if not s.telas: return
        sc = s.sc; d = {i: dict(w=w, h=h, r=r, q=[]) for i, _, w, h, r in s.telas}
        for f in range(n):
            s.cam.data.lens = s.lens[f + 1]; sc.frame_set(f)
            for i, o, w, h, r in s.telas:
                q = []
                for x, z in ((-w / 2, h / 2), (w / 2, h / 2), (w / 2, -h / 2), (-w / 2, -h / 2)):
                    v = world_to_camera_view(sc, s.cam, o.matrix_world @ Vector((x, 0, z))); q += [round(v.x, 5), round(1 - v.y, 5)]
                d[i]['q'].append(q)
        json.dump(d, open(os.path.join(pasta, 'telas.json'), 'w'))

