# As cenas do filme. Uso: python cenas3d.py <cena> <pasta> [quadros separados por vírgula] [largura] [amostras]
# A história é um dia na savana: cada argumento do Savanna tem a sua luz, do sol da manhã ao pôr do sol.
from lib import *
UI = os.environ.get('FILME_UI', '/tmp/filme-ui')  # capturas do telas.js
FAV = os.path.join(UI, 'fav')
FONTE = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
BRANCO = '#ffffff'

def tela_img(n):
    p = os.path.join(UI, n + '.png'); return p if os.path.exists(p) else None

def texto(s, tam, mat, pai=None, loc=(0, 0, 0), esp=.05):
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = s; cu.font = bpy.data.fonts.load(FONTE); cu.size = tam
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = esp; cu.bevel_depth = .008
    from lib import _obj
    return _obj('txt', cu, mat, pai, loc, (math.pi / 2, 0, 0))

def pulo(o, t, a, esc=1.0, f=2.1, d=5.5): o.scale = (esc * mola(t, a, f, d),) * 3

def visto(pontos, esp, bev, mat, pai, loc, k=1.0):
    """Um check de pontas redondas."""
    return tubo([(-.32 * k, 0, .02 * k), (-.09 * k, 0, -.22 * k), (.34 * k, 0, .27 * k)], bev, mat, pai, loc)

def visto_reto(k, r, mat, pai, loc):
    g = vazio(pai, loc)
    for (x0, z0), (x1, z1) in (((-.32, .0), (-.08, -.24)), ((-.08, -.24), (.34, .24))):
        a = Vector((x0 * k, 0, z0 * k)); b = Vector((x1 * k, 0, z1 * k)); d = b - a
        o = cilindro(r, d.length + 2 * r, r, mat, g, (a + b) / 2, n=24); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return g


# ---------- brinquedos ----------
def brinquedos():
    P = plastico; V, A, Z, R, G, K = '#ff3d5a', '#ffc931', '#2f8bff', '#8b4dff', '#22c17a', '#ff7ac0'; T = []
    def add(*o): T.append(junta(list(o)))
    # Rosquinha com granulado
    def rosquinha(c, massa='#e9a85c'):
        p = [rosca(.5, .24, P(massa, .45, .1)), rosca(.5, .25, P(c, .2, .8), loc=(0, 0, .04))]
        q = random.Random(3)
        for i in range(16):
            a = i * 2.4; r = .5 + q.uniform(-.13, .13)
            p.append(caixa(.13, .045, .045, .02, P((A, Z, BRANCO, G)[i % 4]), None, (r * math.cos(a), r * math.sin(a), .275), (0, 0, q.random() * 6), 2))
        add(*p)
    def dado(c):
        p = [caixa(.85, .85, .85, .16, P(c, .18, .8))]; w = P(BRANCO)
        for eixo, n in ((0, 1), (1, 3), (2, 5), (3, 4), (4, 2), (5, 6)):
            pos = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)],
                   5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}[n]
            for u, v in pos:
                u *= .22; v *= .22; s = .42 * (1 if eixo % 2 == 0 else -1); a = eixo // 2
                l = [(s, u, v), (u, s, v), (u, v, s)][a]; e = [(.25, 1, 1), (1, .25, 1), (1, 1, .25)][a]; p.append(esfera(.085, w, None, l, e))
        add(*p)
    def bola(c1, c2):
        o = esfera(.5, P(c1, .2, .8)); o.data.materials.append(P(c2, .2, .8))
        for f in o.data.polygons: f.material_index = int((math.atan2(f.center.y, f.center.x) / math.pi * 3) % 2 >= 1)
        add(o)
    def molinha(c):
        pts = [(.33 * math.cos(a), .33 * math.sin(a), -.55 + 1.1 * i / 40) for i, a in ((i, i * math.pi / 4) for i in range(41))]
        add(tubo(pts, .055, P(c, .15, .8)), rosca(.33, .06, P(c, .15, .8), loc=(0, 0, -.56)), rosca(.33, .06, P(c, .15, .8), loc=(0, 0, .56)))
    def chapeu(c1, c2):
        p = [torno([(0, .62), (.07, .6), (.5, -.45), (.46, -.52), (0, -.52)], P(c1, .3, .5)), esfera(.16, P(A, .4, .2), None, (0, 0, .64))]
        for z in (-.3, 0, .28): r = .5 - (z + .45) * .41; p.append(rosca(r - .01, .045, P(c2), loc=(0, 0, z)))
        add(*p)
    def presente(c1, c2):
        f = P(c2, .2, .8); p = [caixa(.85, .85, .7, .06, P(c1, .3, .5)), caixa(.95, .95, .18, .05, P(c1, .3, .5), None, (0, 0, .36)),
             caixa(.16, .97, .92, .03, f, None, (0, 0, .02)), caixa(.97, .16, .92, .03, f, None, (0, 0, .02))]
        for s in (-1, 1): o = rosca(.17, .06, f, loc=(s * .2, 0, .6), rot=(math.pi / 2, 0, 0)); p.append(o)
        add(*p)
    def estrelinha(c): add(placa([estrela(5, .62, .33, .12)], .3, .09, P(c, .2, .8), encolhe=False))
    def pato():
        y = P('#ffd21f', .25, .7)
        add(esfera(.5, y, None, (0, 0, -.1), (1.15, .9, .75)), esfera(.32, y, None, (.32, 0, .42)), esfera(.14, P('#ff7a1a', .25, .6), None, (.66, 0, .38), (1.2, 1.1, .45)),
            esfera(.25, y, None, (-.5, 0, .12), (1, .6, .9)), *[esfera(.05, P('#1b1b22', .1, 1), None, (.56, s * .16, .52)) for s in (-1, 1)])
    def engrenagem(c):
        p = []
        for i in range(40):
            a = 2 * math.pi * i / 40; r = .58 if (i % 5) in (0, 1) else .43; p.append((r * math.cos(a), r * math.sin(a)))
        add(placa([p, [(.17 * math.cos(-a), .17 * math.sin(-a)) for a in [i * math.pi / 12 for i in range(24)]]], .28, .035, P(c, .25, .6), encolhe=False))
    def corda(c):
        add(cilindro(.09, .7, .05, P('#d9dbe3', .15, .5, .8)), rosca(.24, .1, P(c, .2, .8), loc=(-.25, 0, .5), rot=(math.pi / 2, 0, 0)), rosca(.24, .1, P(c, .2, .8), loc=(.25, 0, .5), rot=(math.pi / 2, 0, 0)))
    def catavento():
        p = [cilindro(.05, 1.1, .03, P(BRANCO), None, (0, .12, -.55)), esfera(.09, P(BRANCO), None, (0, -.12, 0))]
        for i, c in enumerate((V, A, Z, G)):
            a = i * math.pi / 2; q = [(0, 0), (.55, .06), (.5, .42), (.18, .3)]
            q = [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in q]; p.append(placa([arredonda(q, .08)], .07, .02, P(c, .25, .7), encolhe=False))
        add(*p)
    for f in (lambda: rosquinha(K), lambda: dado(V), lambda: bola(V, BRANCO), lambda: molinha(Z), lambda: chapeu(R, A), lambda: presente(Z, A), lambda: estrelinha(A), pato,
              lambda: engrenagem(G), lambda: corda(V), catavento, lambda: bola(Z, A), lambda: dado(Z), lambda: rosquinha('#7a4a33'), lambda: estrelinha(K), lambda: presente(K, BRANCO),
              lambda: chapeu(Z, BRANCO), pato, lambda: bola(G, BRANCO), lambda: molinha(V), lambda: engrenagem(R), lambda: dado(G), lambda: rosquinha(Z), lambda: corda(G), catavento, lambda: presente(G, V), lambda: estrelinha(V), lambda: bola(R, K),
              lambda: pato(), lambda: dado(A), lambda: bola(K, BRANCO), lambda: estrelinha(Z), lambda: rosquinha(K), lambda: engrenagem(V), lambda: chapeu(G, A), lambda: presente(R, A), lambda: molinha(A), lambda: bola(V, A), lambda: dado(R), lambda: estrelinha(G)): f()
    return T


def agulha(pai=None, esc=1.0):
    svg = open(os.path.join(AQUI, '..', '..', 'icon.svg')).read(); d = re.findall(r'<path d="([^"]+)"', svg)[1]
    from lib import _bez
    g = vazio(pai); g.scale = (esc,) * 3
    placa(None, .1, .03, plastico('#5a4141', .14, 1), g, rot=(0, 0, math.radians(43)), bez=_bez(d)); esfera(.12, plastico('#f1ece4', .15, .6, .3), g, esc=(1, 1, .8)); return g


def cena_firula():
    """O navegador soterrado de brinquedos, até a agulha da bússola varrer tudo."""
    s = Cena('firula', 6, ('#ff4b45', '#ffb79c'), '#ff7f63', chave='#fff3ea', contra='#ffd2c0')
    J = s.janela('velho', 5.4, 3.375, tela_img('velho'), buraco=False); T = brinquedos(); n = round(s.dur * FPS)
    R = random.Random(11); ag = agulha(None, 1.0)
    G = 4.25  # a hora em que a agulha chega
    def janela(t):
        J.location = (0, .7 + 9 * entra(rampa(t, G + .1, G + .9), 2), -2.4 + 4.35 * mola(t, .05, 1.6, 6) + 7 * entra(rampa(t, G + .1, G + .9), 2))
        J.rotation_euler = (-.1 - 2.6 * entra(rampa(t, G + .1, G + 1), 1.5), .03 * math.sin(t * 9) * rampa(t, .8, 2.5) * (1 - rampa(t, G, G + .1)), .05 * math.sin(t * 7) * rampa(t, .8, 2.5) + 1.2 * rampa(t, G + .1, G + 1))
    def varre(t):
        e = rampa(t, G - .45, G); ag.location = (0, -1.7, mix(9, .75, sai(e, 2)) + 2.6 * suave(rampa(t, G + .7, G + 1.5)))
        w = suave(rampa(t, G + .7, G + 1.5)); ag.rotation_euler = (1.45 * w, 0, -(min(t, G + .7) - G + .6) * 7.5 - w * .9); ag.scale = (4.4 * suave(rampa(t, G - .5, G - .1)),) * 3
    # Física: os brinquedos caem um a um; a janela e a agulha empurram.
    sc = s.sc; sc.frame_start, sc.frame_end = 0, n + 2
    bpy.ops.rigidbody.world_add(); rw = sc.rigidbody_world; rw.substeps_per_frame = 20; rw.solver_iterations = 20; rw.point_cache.frame_end = n + 2; sc.gravity = (0, 0, -13)
    def rb(o, tipo, forma, **k):
        C.view_layer.objects.active = o; o.select_set(True); bpy.ops.rigidbody.object_add(type=tipo); b = o.rigid_body; b.collision_shape = forma
        for a, v in k.items(): setattr(b, a, v)
        o.select_set(False); return b
    piso = caixa(60, 60, 1, .01, None, None, (0, 0, -.5)); rb(piso, 'PASSIVE', 'BOX', friction=.7)
    par = [caixa(.4, 12, 14, .01, None, None, (x, 0, 7)) for x in (-4.1, 4.1)] + [caixa(12, .4, 14, .01, None, None, (0, -2.6, 7)), caixa(12, .4, 14, .01, None, None, (0, 1.9, 7))]
    for o in par: rb(o, 'PASSIVE', 'BOX', kinematic=True, friction=.1)
    cj = caixa(5.6, .3, 3.6, .02, None); ca = caixa(8.8, .55, 1.3, .02, None)
    for o in (cj, ca): rb(o, 'PASSIVE', 'BOX', kinematic=True, friction=.4)
    for o in par:
        for f, z in ((0, 7), (round((G - .1) * FPS), 7), (round((G - .1) * FPS) + 1, -60)): o.location.z = z; o.keyframe_insert('location', frame=f)
        for c_ in range(3):
            for kp in o.animation_data.action.fcurve_ensure_for_datablock(o, 'location', index=c_).keyframe_points: kp.interpolation = 'CONSTANT'
    for f in range(0, n + 3):
        t = f / FPS; janela(t); varre(t); cj.location = J.location; cj.rotation_euler = J.rotation_euler; ca.rotation_euler = ag.rotation_euler; ca.location = ag.location
        if t > G + .7: ca.location.z = 20
        for o in (cj, ca): o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
    for i, o in enumerate(T):
        a = .4 + 3.1 * (i / len(T)) ** .8; e = R.uniform(.95, 1.3); o.scale = (e,) * 3
        o.location = (3 * i, -90, 5); o.keyframe_insert('location', frame=0); lugar = (R.uniform(-2.9, 2.9), R.uniform(-2.0, -.5) if i % 6 else 1.3, 6.6); o.rotation_euler = [R.uniform(0, 6) for _ in range(3)]
        b = rb(o, 'ACTIVE', 'CONVEX_HULL', mass=1, friction=.5, restitution=.45, linear_damping=.05, angular_damping=.1); b.kinematic = True
        k = round(a * FPS); o.location = lugar; o.keyframe_insert('location', frame=k - 2)
        for c_ in range(3):
            for kp in o.animation_data.action.fcurve_ensure_for_datablock(o, 'location', index=c_).keyframe_points: kp.interpolation = 'CONSTANT'
        b.keyframe_insert('kinematic', frame=k - 1); b.kinematic = False; b.keyframe_insert('kinematic', frame=k)
    traj = [[] for _ in T]; ant = [None] * len(T)
    for f in range(0, n + 3):
        sc.frame_set(f); dg = C.evaluated_depsgraph_get()
        for i, o in enumerate(T):
            m = o.evaluated_get(dg).matrix_world; q = m.to_euler('XYZ', ant[i]) if ant[i] else m.to_euler('XYZ'); ant[i] = q; traj[i].append((m.to_translation(), q.copy()))
    for o in T + par + [piso, cj, ca]:
        o.animation_data_clear()
        C.view_layer.objects.active = o; o.select_set(True); bpy.ops.rigidbody.object_remove(); o.select_set(False)
    bpy.ops.rigidbody.world_remove()
    for o in (*par, piso, cj, ca): bpy.data.objects.remove(o)
    def caem(t):
        f = max(0, min(n + 2, round(t * FPS)))
        for o, tr in zip(T, traj): o.location, o.rotation_euler = tr[f]
    s.move(janela, J); s.move(varre, ag); s.move(caem, *T)
    def cam(t):
        tr = .06 * math.exp(-5 * max(0, t - G)) * (t > G); z = mix(0, 1.6, suave(rampa(t, G + .8, s.dur)))
        s.camera((mix(-1.3, .9, suave(t / s.dur)) + tr * math.sin(t * 60), -14.2 + .9 * rampa(t, 0, G), 3.1 + tr * math.cos(t * 50) + z), (0, 0, 2.45 + z * 1.2))
    s.move(cam); return s


def cena_savanna():
    """A agulha cai no lugar e o ícone se monta."""
    s = Cena('savanna', 4, ('#ffab1f', '#ffe7b5'), '#f7b04a', chave='#fffaf0', contra='#ffe0b0')
    r, e = icone(esc=1.35); ar = [acacia((-5.6, 6, 0), 1.05, sem=1), acacia((6.2, 8.5, 0), 1.3, sem=2), acacia((-9.6, 13, 0), 1.2, sem=3)]
    def an(t):
        k = mola(t, .0, 1.5, 4.6); r.scale = (1.35 * mix(.2, 1, k),) * 3; r.location = (0, 0, 1.75 + .06 * math.sin(t * 1.6)); r.rotation_euler = (.03 * math.sin(t * 1.3), 0, (1 - k) * 2.6 + .1 * math.sin(t * .9 - .6))
        d = mola(t, .35, .9, 2.1); e.location = (0, mix(-6, -.33, sai(rampa(t, .1, .6), 3)), 0); e.rotation_euler = (0, (1 - d) * 9.4, 0)
    def arv(t):
        for i, a in enumerate(ar): a.scale = ((1.05, 1.3, 1.2)[i] * mola(t, .45 + i * .15, 1.7, 5),) * 3
    s.move(an, r, e); s.move(arv, *ar)
    s.move(lambda t: s.camera((mix(1.4, -.5, sai(t / s.dur, 3)), mix(-9.5, -13.6, sai(rampa(t, 0, 1.4), 3)) - .1 * t, 2.3), (0, 0, mix(1.75, 2.45, sai(rampa(t, 0, 1.4), 3))))); return s


def quebra(R=.62):
    """Peça de quebra-cabeça: pinos em cima e à esquerda, encaixes embaixo e à direita."""
    p = []
    def lado(a, b, s):
        a, b = Vector(a), Vector(b); u = (b - a).normalized(); n = Vector((u.y, -u.x)) * s; m = (a + b) / 2; r = .3 * R; c = m + n * r * .78
        p.extend([a, a + (m - a) * .3, m - u * r * .86 - n * .01])
        for i in range(19): w = math.radians(-40 + 260 * i / 18); p.append(c - u * r * math.cos(w) + n * r * math.sin(w))
        p.extend([m + u * r * .86 - n * .01, b - (b - m) * .3])
    lado((R, R), (-R, R), -1 * -1); lado((-R, R), (-R, -R), 1); lado((-R, -R), (R, -R), -1); lado((R, -R), (R, R), -1)
    return [tuple(v) for v in p]


def cena_motor():
    """O motor do Safari (a turbina) e as extensões (as peças) se encaixando em volta."""
    s = Cena('motor', 5, ('#1f6bff', '#bfe1ff'), '#4d94ff', chave='#ffffff', contra='#cfe4ff')
    g = vazio(None, (0, 0, 1.8)); ouro = plastico('#f0b04e', .2, .7, .35); br = plastico('#f7f9ff', .2, .8); az = plastico('#0f3fae', .3, .6)
    rosca(1.42, .2, br, g, rot=(math.pi / 2, 0, 0)); rosca(1.42, .09, ouro, g, (0, -.17, 0), (math.pi / 2, 0, 0)); cilindro(1.34, .3, .05, az, g, (0, .2, 0), (math.pi / 2, 0, 0))
    tb = vazio(g)
    for i in range(14):
        a = 2 * math.pi * i / 14; h = vazio(tb, rot=(0, a, 0)); caixa(.3, .05, .86, .024, ouro if i % 2 else plastico('#ffd58a', .2, .7, .25), h, (0, -.02, .74), (0, 0, .75), 3)
    cilindro(.42, .34, .1, az, tb, (0, -.1, 0), (math.pi / 2, 0, 0)); brilho4(.36, g, plastico('#ffd58a', .2, .7), .06, (0, -.31, 0))
    pcs = []
    for i, (c, x, z, rz) in enumerate((('#ff4d5e', -2.55, .72, 0), ('#ffc62e', 2.55, .72, 0), ('#23c483', -2.55, -.75, 0), ('#9a5cff', 2.55, -.75, 0))):
        q = vazio(g); placa([arredonda(quebra(), .07, 3)], .34, .06, plastico(c, .2, .8), q, encolhe=False); pcs.append((q, x, z, .75 + i * .38))
    ped = cilindro(1.0, .34, .1, br, None, (0, 0, .13)); nv = [nuvem((-6.5, 9, 4.0), 1.1), nuvem((7, 11, 3.2), 1.3)]
    def an(t):
        k = mola(t, .0, 1.6, 5); g.scale = (k * (1 + sum(.035 * math.exp(-7 * max(0, t - a - .3)) * math.sin(22 * max(0, t - a - .3)) for *_, a in pcs)),) * 3
        g.rotation_euler = (0, 0, .28 * math.sin(t * .8 - .9)); tb.rotation_euler = (0, 2.2 * t + 1.6 * t * t, 0)
        for q, x, z, a in pcs:
            e = mola(t, a, 1.9, 6); q.location = (mix(x * 3.4, x * .92, e), mix(-3, -.02, e), mix(z * 4 + 2, z, e)); q.rotation_euler = (mix(3, 0, e), mix(-4, 0, e), mix(2, 0, e)); q.scale = (lim(rampa(t, a - .05, a + .1)),) * 3
        for i, n in enumerate(nv): n.location.x = (-6.5, 7)[i] + .25 * t
    s.move(an, g, tb, *[p[0] for p in pcs], *nv)
    s.move(lambda t: s.camera((mix(-2.2, 1.2, suave(t / s.dur)), mix(-11.5, -13.6, sai(rampa(t, 0, 1), 3)), 2.9), (0, 0, 2.5))); return s


def orbe(pai=None, r=.62):
    """A IA: uma esfera de vidro com a estrela acesa dentro."""
    g = vazio(pai); esfera(r, vidro('#f3e8ff', .02, 1.18), g); e = brilho4(r * .62, g, plastico('#ffd9ff', .3, .2, brilho=1.6), r * .22); rosca(r * 1.35, .035, plastico('#ffffff', .15, .8), g, rot=(.5, .35, 0)); return g, e


def cena_ia():
    s = Cena('ia', 7, ('#7a2ff2', '#efc2ff'), '#9a5cf0', chave='#fff6ff', contra='#e3c8ff')
    J = s.janela('ai', 6.6, 6.6 * 540 / 1176, tela_img('ai')); g, e = orbe(); ar = acacia((-7.6, 10, 0), 1.3, '#c04fd0', '#4a2468', 4); ar2 = acacia((8, 12, 0), 1.5, '#d868c8', '#4a2468', 5)
    es = [brilho4(k, None, plastico(c, .2, .8), k * .4) for k, c in ((.24, '#ffd24a'), (.17, '#ff7ac8'), (.2, '#7fe0ff'))]
    def an(t):
        k = mola(t, .05, 1.4, 5); J.location = (0, mix(3, 0, k), mix(-2.6, 1.85, k)); J.rotation_euler = (-.04, 0, mix(.5, 0, sai(rampa(t, 0, 2.2), 3)) - .05 * math.sin(t * .7))
        a = sai(rampa(t, .5, 2.0), 3); w = mix(5.6, 0, a); g.location = (3.8 * math.cos(w) + .05 * math.sin(t), -1.0 - 1.0 * abs(math.sin(w)), 1.55 + 1.3 * math.sin(w) + .09 * math.sin(t * 2)); pulo(g, t, .45)
        e.rotation_euler = (math.pi / 2, .35 * math.sin(t * 1.7), .5 * math.sin(t * 1.2))
        for i, o in enumerate(es):
            f = t * 1.5 + i * 2.1; o.location = tuple(Vector(g.location) + Vector((.55 * math.cos(f) + .12, .5 * math.sin(f), .95 * math.sin(f + i * .3)))); o.scale = (mola(t, .9 + i * .15),) * 3; o.rotation_euler = (math.pi / 2, f * .6, 0)
    s.move(an, J, g, e, *es)
    s.move(lambda t: s.camera((mix(-1.3, .4, suave(t / s.dur)), mix(-14.8, -13.6, suave(t / s.dur)), 2.9), (0, 0, 2.52))); return s


def cena_memoria():
    """As abas paradas congelam e a memória delas vai para a IA."""
    s = Cena('memoria', 6, ('#0a1f73', '#79b8ff'), '#3b6fe0', chave='#eaf3ff', contra='#9cc4ff', mundo=.5)
    abas = []; gelo = vidro('#cfeaff', .12, 1.2); amb = luz_mat('#ffb638', 5)
    for i, f in enumerate(('gmail', 'youtube', 'nyt', 'booking', 'maps', 'reddit', 'github', 'notion')):
        c, l = i % 4, i // 4; g = vazio(None, (-3.7 + c * 1.5 + l * .35, 1.0 - l * 1.9, .95 * (1 - l))); caixa(1.3, .2, 1.05, .098, plastico('#ffffff', .25, .6), g, (0, 0, .56))
        me = placa([rret(.56, .56, .01, 1)], .012, .002, None, g, (0, -.11, .56)); bpy.data.objects.remove(me)
        me = bpy.data.meshes.new('f'); me.from_pydata([(-.29, 0, -.29), (.29, 0, -.29), (.29, 0, .29), (-.29, 0, .29)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new()
        for k, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): u.data[k].uv = q
        from lib import _obj
        _obj('f', me, img_mat(os.path.join(FAV, f + '.png')), g, (0, -.104, .56))
        ge = caixa(1.52, .62, 1.3, .12, gelo, g, (0, 0, .65), seg=4); b = esfera(.17, amb); abas.append((g, ge, b, 1.35 + .3 * (c + l * .5)))
    caixa(6.4, 1.3, .95, .16, plastico('#5b8cff', .25, .7), None, (-1.45, 1.05, .47)); o, e = orbe(None, .95); lz = bpy.data.lights.new('q', 'POINT'); lz.energy = 260; lz.color = cor('#ffb85a'); lz.shadow_soft_size = .8; from lib import _obj; pl = _obj('q', lz, None, o, (0, -.5, 0)); pl.visible_camera = pl.visible_transmission = False
    R = random.Random(5); neve = [placa([estrela(6, .11, .035)], .03, .008, plastico('#ffffff', .3, .3), encolhe=False) for _ in range(26)]; pos = [(R.uniform(-6, 6), R.uniform(-4, 5), R.uniform(0, 7), R.random() * 6) for _ in neve]
    CH = Vector((3.25, -.2, 1.75))
    def an(t):
        n = 0
        for i, (g, ge, b, a) in enumerate(abas):
            g.scale = (mola(t, .05 + i * .06, 1.9, 6),) * 3; k = mola(t, a, 2.4, 7); ge.scale = (k, k, k); g.rotation_euler = (0, .05 * math.sin(t * 2.2 + i) * (1 - rampa(t, a - .2, a)), 0)
            u = rampa(t, a + .1, a + 1.0); v = suave(u); p = Vector(g.location) + Vector((0, -.3, 1.0)); q = p.lerp(CH, v); q.z += 1.5 * math.sin(math.pi * v); b.location = q; b.scale = (math.sin(math.pi * min(1, u * 1.05)) ** .5 if 0 < u < .95 else 0,) * 3
            n += .09 * mola(t, a + .95, 2.2, 6)
        o.location = tuple(CH + Vector((0, 0, .07 * math.sin(t * 2)))); o.scale = ((.55 + n) * mola(t, .3),) * 3; e.rotation_euler = (math.pi / 2, .4 * math.sin(t * 1.5), .4 * math.sin(t))
        for f, (x, y, z, w) in zip(neve, pos): f.location = (x + .3 * math.sin(t + w), y, (z - t * .7) % 7); f.rotation_euler = (t + w, t * .7, w); f.scale = (rampa(t, .9, 1.6),) * 3
    s.move(an, o, e, *neve, *[x for a in abas for x in a[:3]])
    s.move(lambda t: s.camera((mix(-1.6, .8, suave(t / s.dur)), mix(-13.2, -14.0, suave(t / s.dur)), 3.5), (0, 0, 2.3))); return s


def cena_dia():
    """Agenda, tarefas e notas."""
    s = Cena('dia', 5, ('#4fae2b', '#e9f8c4'), '#86cf52', chave='#fffef2', contra='#eaffd0')
    P = plastico; W = P('#ffffff', .25, .6); cz = P('#dfe3ea', .4, .2)
    a = vazio(None, (-3.1, 0, 0)); caixa(1.95, .5, 1.95, .16, W, a, (0, 0, 1.05)); caixa(1.97, .53, .56, .16, P('#ff4a4a', .22, .8), a, (0, 0, 1.79))
    for x in (-.5, .5): rosca(.13, .045, P('#d5d8e2', .12, .6, .8), a, (x, 0, 2.1), (0, math.pi / 2, 0))
    dd = [caixa(.25, .06, .21, .028, cz, a, (-.66 + (k % 5) * .33, -.26, 1.28 - (k // 5) * .31), seg=3) for k in range(10)] ; hoje = caixa(.31, .12, .27, .055, P('#ff4a4a', .2, .8), a, (0, -.29, .97), seg=4)
    b = vazio(None, (0, -.3, 0)); caixa(1.95, .3, 2.2, .14, P('#2f86ff', .22, .8), b, (0, 0, 1.15)); caixa(1.7, .1, 1.85, .05, W, b, (0, -.17, 1.07)); caixa(.8, .36, .26, .1, P('#ffc62e', .2, .8), b, (0, -.02, 2.22))
    vs = []
    for k in range(3):
        z = 1.62 - k * .52; caixa(.36, .1, .36, .049, cz, b, (-.52, -.23, z)); caixa(.84, .07, .13, .034, cz, b, (.24, -.22, z), seg=4); q = vazio(b, (-.52, -.32, z)); caixa(.4, .1, .4, .049, P('#1fbf6b', .2, .8), q); visto_reto(.42, .034, W, q, (0, -.08, .01)); vs.append(q)
    c = vazio(None, (3.1, 0, 0)); caixa(1.8, .42, 2.1, .13, P('#fff6d6', .4, .3), c, (0, 0, 1.08)); caixa(1.82, .45, .42, .13, P('#ffc62e', .22, .8), c, (0, 0, 1.94))
    ln = []
    for k in range(4): q = vazio(c, (-.62, -.225, 1.45 - k * .3)); L_ = (1.24, 1.0, 1.15, .7)[k]; caixa(L_, .05, .085, .024, P('#c9a63a', .4, .2), q, (L_ / 2, 0, 0), seg=3); ln.append((q, L_))
    lp = vazio(c); cilindro(.1, .95, .02, P('#ff7a2e', .25, .7), lp, (0, 0, .72), n=6 * 6); torno([(0, 0), (.03, .05), (.1, .25)], P('#f3cf9d', .5, .1), lp); cilindro(.105, .16, .03, P('#ff9fc4', .4, .3), lp, (0, 0, 1.27)); lp.rotation_euler = (.5, .6, 0)
    ar = [acacia((-8, 10, 0), 1.3, '#3f9a3a', sem=6), acacia((8.5, 12, 0), 1.6, '#3f9a3a', sem=7)]
    def an(t):
        for i, g in enumerate((a, b, c)):
            k = mola(t, .1 + i * .28, 1.8, 5.2); g.scale = (k,) * 3; g.location.z = .28 * abs(math.sin(math.pi * rampa(t, 3.6 + i * .16, 4.0 + i * .16))); g.rotation_euler = (0, 0, (1 - k) * 1.6 + (.2, 0, -.2)[i] + .05 * math.sin(t * 1.4 + i))
        hoje.scale = (mola(t, .95, 2.4, 6),) * 3; hoje.location.x = mix(-.66, .0, suave(rampa(t, 1.5, 1.9)))
        for k, q in enumerate(vs): q.scale = (mola(t, 1.3 + k * .5, 2.6, 7),) * 3
        for k, (q, L_) in enumerate(ln): v = rampa(t, 1.4 + k * .5, 1.85 + k * .5); q.scale = (v, float(v > 0), float(v > 0))
        k = min(3, max(0, int((t - 1.4) / .5))); u = rampa(t, 1.4 + k * .5, 1.85 + k * .5); fim = suave(rampa(t, 3.4, 3.9)); lp.location = (-.62 + ln[k][1] * u + .35 * fim, -.28 - .3 * fim, 1.45 - k * .3 + .02 * math.sin(t * 40) * (0 < u < 1))
    s.move(an, a, b, c, hoje, lp, *vs, *[q for q, _ in ln]); s.move(lambda t: s.camera((mix(1.5, -.9, suave(t / s.dur)), mix(-12.4, -13.4, sai(t / 1.2, 3)), 3.2), (0, 0, 2.12))); return s


def balao(c, w=1.5, h=.8, ondas=5):
    g = vazio(); m = plastico(c, .2, .8); pts = rret(w, h, h * .36, 10); placa([pts], .3, .1, m, g); placa([arredonda([(-w * .32, -h * .3), (-w * .02, -h * .3), (-w * .36, -h * .78)], .05)], .24, .06, m, g, encolhe=False)
    bs = [caixa(.09, .1, .4, .044, plastico('#ffffff', .3, .4), g, (-.36 + i * .18, -.17, 0), seg=4) for i in range(ondas)]; return g, bs


def cena_meet():
    s = Cena('meet', 7, ('#ff3b86', '#ffd3e2'), '#ff85b2', chave='#fff8fb', contra='#ffd5e6')
    J = s.janela('meet', 6.5, 6.5 * 540 / 1096, tela_img('meet')); B = [balao(c) for c in ('#1fbf6b', '#2f86ff', '#a052ff')]
    mic = vazio(); cilindro(.3, .95, .29, plastico('#f4f5fa', .2, .8), mic, (0, 0, 1.35)); caixa(.62, .62, .07, .03, plastico('#ff3b5c', .2, .8), mic, (0, 0, 1.2))
    tubo([(-.48, 0, 1.35), (-.42, 0, 1.0), (0, 0, .72), (.42, 0, 1.0), (.48, 0, 1.35)], .055, plastico('#3a3f55', .2, .7), mic); cilindro(.055, .7, .03, plastico('#3a3f55', .2, .7), mic, (0, 0, .4)); cilindro(.42, .12, .05, plastico('#3a3f55', .2, .7), mic, (0, 0, .06))
    ar = [acacia((-8, 11, 0), 1.4, '#ff5f98', '#7a2350', 8), acacia((8.6, 13, 0), 1.6, '#ff5f98', '#7a2350', 9)]; lug = ((-3.75, -1.0, 2.75), (3.7, -1.3, 2.95), (-3.95, -1.5, 1.3))
    def an(t):
        k = mola(t, .05, 1.4, 5); J.location = (0, mix(3, 0, k), mix(-2.6, 1.85, k)); J.rotation_euler = (-.04, 0, mix(-.45, 0, sai(rampa(t, 0, 2.2), 3)) + .05 * math.sin(t * .7))
        for i, (g, bs) in enumerate(B):
            a = 1.0 + i * 1.5; k = mola(t, a, 1.8, 5); p = lug[i]; g.location = (mix(p[0] * .5, p[0], k), mix(-.4, p[1], k), p[2] + .07 * math.sin(t * 1.8 + i * 2)); g.scale = (k * .95,) * 3; g.rotation_euler = (0, .06 * math.sin(t * 1.5 + i), (.35, -.35, .4)[i] * (1 - .3 * k))
            for j, b in enumerate(bs): b.scale = (1, 1, .35 + .75 * abs(math.sin(t * 7.5 + j * 1.3 + i)) * (1 - .65 * rampa(t, a + 1.3, a + 1.6)))
        mic.location = (3.7, -1.9, 0); mic.rotation_euler = (0, .06 * math.sin(t * 2.2), -.35); pulo(mic, t, .5)
    s.move(an, J, mic, *[x for g, bs in B for x in [g] + bs]); s.move(lambda t: s.camera((mix(1.4, -.7, suave(t / s.dur)), mix(-14.8, -14.0, suave(t / s.dur)), 2.9), (0, 0, 2.5))); return s


def elo(c):
    """Um link: dois elos de corrente."""
    g = vazio(); m = plastico(c, .16, .9)
    for x, rx in ((-.2, 0), (.2, math.pi / 2)):
        p = [(x + .2 * math.cos(a) + (.13 if math.cos(a) > 0 else -.13), .19 * math.sin(a), 0) for a in [i * math.pi / 6 + .01 for i in range(12)]]; tubo(p, .075, m, g, rot=(rx, 0, 0), fecha=True)
    return g


# ---------- faixa de perfis ----------
def faixa(n, cursor, larg=220.0, atual=0):
    """As contas de ProfileDock.slots (kite-browser, UI/ProfileDock.swift): centro e tamanho de cada bolinha, em pontos.
    Sob o mouse 44, os vizinhos 33, os outros 22. O ponto sob o mouse fica parado enquanto os vizinhos crescem."""
    vao = 8.0
    def poe(ts, x):
        r = []
        for q in ts: r.append((x + q / 2, q)); x += q + vao
        return r
    tot = lambda ts: sum(ts) + vao * (n - 1)
    if cursor is None: ts = [8.0 if i == atual else 6.0 for i in range(n)]; return poe(ts, (larg - tot(ts)) / 2)
    b = min(22.0, (larg - vao * (n - 1)) / n * .85); rep = poe([b] * n, (larg - tot([b] * n)) / 2)
    ts = [b + b * (math.cos(min(abs(cursor - c) / 60, 1) * math.pi) + 1) / 2 for c, _ in rep]; sobra = larg - vao * (n - 1)
    if sum(ts) > sobra: ts = [q * sobra / sum(ts) for q in ts]
    g = poe(ts, 0)
    if cursor <= rep[0][0]: a = g[0][0] + cursor - rep[0][0]
    elif cursor >= rep[-1][0]: a = g[-1][0] + cursor - rep[-1][0]
    else:
        i = max(k for k in range(n) if rep[k][0] <= cursor); u = (cursor - rep[i][0]) / (rep[i + 1][0] - rep[i][0]); a = mix(g[i][0], g[i + 1][0], u)
    return poe(ts, max(0, min(cursor - a, larg - tot(ts))))

def cena_bolinhas():
    """O mouse passa da esquerda para a direita e as bolinhas dos perfis crescem, como na Dock do Mac."""
    s = Cena('bolinhas', 5, ('#4b35e8', '#d3d4ff'), '#8a86f7', chave='#ffffff', contra='#dcdcff'); P = plastico; K = .066; LG, AL = 220, 56; W = P('#ffffff', .22, .7)
    base = vazio(None, (0, 0, .75)); placa([rret(LG * K + .7, AL * K + .5, .62, 14)], .5, .09, P('#f3f3f8', .3, .6), base, (0, .42, AL * K / 2)); X = lambda x: (x - LG / 2) * K
    cores = ('#2f7bff', '#ff8a2e', '#14b87a', '#9a4dff', '#ff3f7f', '#b4b6c6'); n = len(cores); bol = []
    for i, c in enumerate(cores):
        g = vazio(base); cilindro(1, .34, .1, P(c, .16, .9), g, rot=(math.pi / 2, 0, 0)); ic = vazio(g, (0, -.19, 0)); M = W if i < 5 else P('#5b5c68', .3, .4)
        if i == 0: caixa(.98, .16, .66, .1, M, ic, (0, 0, -.06)); tubo([(-.2, 0, .26), (-.2, 0, .43), (.2, 0, .43), (.2, 0, .26)], .055, M, ic); caixa(1.0, .18, .06, .02, P(c), ic, (0, 0, -.04), seg=2)
        elif i == 1: placa([arredonda([(-.6, .02), (0, .56), (.6, .02), (.42, .02), (.42, -.46), (-.42, -.46), (-.42, .02)], .05)], .16, .035, M, ic, encolhe=False); caixa(.22, .18, .34, .03, P(c), ic, (0, 0, -.3), seg=2)
        elif i == 2:
            placa([arredonda([(-.74, .1), (0, .44), (.74, .1), (0, -.24)], .04)], .14, .03, M, ic, encolhe=False); placa([arredonda([(-.4, -.13), (0, -.32), (.4, -.13), (.4, -.36), (0, -.54), (-.4, -.36)], .05)], .12, .03, M, ic, encolhe=False)
            tubo([(.62, 0, .06), (.62, 0, -.38)], .035, M, ic)
        elif i == 3:
            for p, b, e in (((-.2, -.36), 1, .19), ((.34, -.24), 1, .19)): esfera(.19, M, ic, (p[0], 0, p[1]), (1.15, .5, .9))
            tubo([(-.03, 0, -.34), (-.03, 0, .36)], .045, M, ic); tubo([(.51, 0, -.22), (.51, 0, .48)], .045, M, ic); tubo([(-.03, 0, .34), (.51, 0, .46)], .085, M, ic)
        elif i == 4: placa([[(.034 * 16 * math.sin(a) ** 3, .034 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) + .05) for a in [k * math.pi / 32 for k in range(5, 60) if abs(k - 32) > 1]]], .2, .035, M, ic, encolhe=False)
        else: caixa(.82, .14, .15, .06, M, ic); caixa(.15, .14, .82, .06, M, ic)
        bol.append((g, ic))
    pt = esfera(1, P('#2a2a33', .3, .4), base, (0, 0, 0))
    seta = vazio(); f = [(0, 0), (0, -1.0), (.235, -.79), (.385, -1.13), (.545, -1.06), (.395, -.725), (.71, -.71)]
    placa([arredonda(f, .035)], .16, .05, P('#ffffff', .2, .8), seta, encolhe=False); cx, cz = .24, -.56
    placa([arredonda([(cx + (x - cx) * .74, cz + (z - cz) * .77 - .01) for x, z in f], .02)], .1, .02, P('#101014', .25, .8), seta, (0, -.1, 0), encolhe=False)
    # O mouse atravessa a faixa. A mola é a do app: 0,24 s com um pouco de volta.
    T0, T1 = .65, 3.85; mouse = lambda t: mix(-56, LG + 56, .5 * suave((t - T0) / (T1 - T0)) + .5 * lim((t - T0) / (T1 - T0))); dt = 1 / 240; w = 2 * math.pi / .24; z = .88
    alvo = lambda t: (lambda m: faixa(n, m if 0 <= m <= LG else None))(mouse(t)); x = [[c, q, 0.0] for c, q in alvo(0)]; v = [[0.0] * 3 for _ in x]; filme = []
    for k in range(-24, round((s.dur + .3) / dt)):
        t = k * dt; al = alvo(t); ab = float(0 <= mouse(t) <= LG)
        for i in range(n):
            for j, d in enumerate((*al[i], ab)): v[i][j] += (w * w * (d - x[i][j]) - 2 * z * w * v[i][j]) * dt; x[i][j] += v[i][j] * dt
        filme.append([tuple(a) for a in x])
    def an(t):
        q = filme[max(0, min(len(filme) - 1, round(t / dt) + 24))]; e = mola(t, .02, 1.6, 6); base.scale = (e,) * 3; base.rotation_euler = (0, 0, mix(-.16, .1, suave(t / s.dur)))
        for (g, ic), (c, d, a) in zip(bol, q): r = d / 2 * K; g.location = (X(c), -.02 - r * .17, (12 + d / 2) * K); g.scale = (r,) * 3; ic.scale = (max(.001, a),) * 3
        c, _, a = q[0]; pt.location = (X(c), .12, 6 * K); pt.scale = (max(.0001, 2 * K * a),) * 3
        m = mouse(t); seta.location = (X(m), -1.15, .75 + 31 * K - .25 * math.sin(math.pi * lim((t - T0) / (T1 - T0)))); seta.scale = (1.15,) * 3
    s.move(an, base, pt, seta, *[o for b in bol for o in b])
    def cam(t):
        # De perto, acompanhando o mouse, e no fim a faixa inteira.
        p = suave((t - .3) / 1.0) * (1 - suave((t - 3.2) / 1.1)); cx = X(max(20, min(LG - 20, mouse(t)))) * .62; s.camera((mix(0, cx - .5, p), mix(-26.5, -15.5, p), mix(3.7, 2.9, p)), (mix(0, cx, p), 0, mix(3.5, 3.05, p)))
    s.move(cam); return s


def cena_perfis():
    """Cada link pula para a porta da sua cor."""
    s = Cena('perfis', 6, ('#12a7d6', '#d6f5ff'), '#5fd0ec', chave='#ffffff', contra='#d8f7ff'); P = plastico; W = P('#ffffff', .22, .7); portas = []
    for i, (c, x) in enumerate((('#2f7bff', -3.0), ('#ff8a2e', 0), ('#9a4dff', 3.0))):
        g = vazio(None, (x, 1.0, 0)); arco = lambda w, h: [(-w / 2, 0)] + [(w / 2, 0)] + [(w / 2 * math.cos(a), h - w / 2 + w / 2 * math.sin(a)) for a in [k * math.pi / 20 for k in range(21)]]
        placa([arredonda(arco(1.9, 2.55), .04, 2), arco(1.36, 2.24)[::-1]], .55, .07, P(c, .2, .8), g, encolhe=False); placa([arco(1.42, 2.27)], .02, .002, luz_mat({'#2f7bff': '#8fbaff', '#ff8a2e': '#ffc48f', '#9a4dff': '#cfa6ff'}[c], 1.1), g, (0, .2, 0), encolhe=False)
        caixa(2.2, 1.5, .16, .07, W, g, (0, -.1, .02)); t_ = vazio(g, (0, 0, 2.95))
        if i == 0: caixa(.72, .26, .48, .1, W, t_); rosca(.15, .045, W, t_, (0, 0, .27), (math.pi / 2, 0, 0)); caixa(.74, .28, .07, .03, P(c), t_, seg=3)
        elif i == 1: placa([arredonda([(-.42, 0), (0, .38), (.42, 0), (.28, 0), (.28, -.34), (-.28, -.34), (-.28, 0)], .05)], .28, .05, W, t_, encolhe=False); caixa(.17, .3, .26, .03, P(c), t_, (0, 0, -.2), seg=3)
        else:
            for sx in (-1, 1): caixa(.4, .08, .52, .035, W, t_, (sx * .19, 0, 0), (0, 0, sx * .3))
            caixa(.07, .14, .54, .03, P(c), t_)
        portas.append((g, t_, c))
    ordem = (1, 0, 2, 0, 1, 2); elos = []
    for k, i in enumerate(ordem): elos.append((elo(portas[i][2]), i, 1.0 + k * .62))
    nv = [nuvem((-7.5, 11, 4.2), 1.2), nuvem((6.5, 12, 4.6), 1.0)]
    def an(t):
        for i, (g, ic, _) in enumerate(portas):
            k = mola(t, .05 + i * .16, 1.8, 5.5); u = sum(.09 * math.exp(-6 * max(0, t - a - 1.02)) * math.sin(20 * max(0, t - a - 1.02)) for _, j, a in elos if j == i); g.scale = (k * (1 - u), k, k * (1 + u)); g.rotation_euler = (0, 0, (.16, 0, -.16)[i])
            ic.location.z = 2.98 + .07 * math.sin(t * 2.4 + i) + u; ic.rotation_euler = (0, 0, .35 * math.sin(t * 1.3 + i))
        for e, i, a in elos:
            u = rampa(t, a, a + 1.05); x1 = (-3.0, 0, 3.0)[i]; x0 = -7.2 if i != 0 else 6.2
            # Dois pulos no chão e o último para dentro da porta.
            if u < .4: v = u / .4; p = (mix(x0, mix(x0, x1, .5), v), mix(-3.2, -2.6, v), .45 + 1.7 * 4 * v * (1 - v))
            elif u < .75: v = (u - .4) / .35; p = (mix(mix(x0, x1, .5), x1, v), mix(-2.6, -1.9, v), .45 + 1.5 * 4 * v * (1 - v))
            else: v = (u - .75) / .25; p = (x1, mix(-1.9, 1.0, v), .45 + .6 * v + 1.0 * 4 * v * (1 - v) * .8)
            e.location = p; e.rotation_euler = (u * 7, u * 5, u * 9); q = 1.15 * lim(u * 12) * (1 - rampa(u, .95, 1)); e.scale = (q,) * 3
        for i, n in enumerate(nv): n.location.x = (-7.5, 6.5)[i] + .3 * t
    s.move(an, *nv, *[x for p in portas for x in p[:2]], *[e[0] for e in elos]); s.move(lambda t: s.camera((mix(-1.8, 1.3, suave(t / s.dur)), mix(-11.8, -12.9, sai(t / 1.4, 3)), 3.3), (0, 0, 2.3))); return s


def cena_depois():
    """Favoritos ficam. O que está em Ler Depois sai da lista quando você lê."""
    s = Cena('depois', 4, ('#ffb400', '#fff2bd'), '#ffcb4a', chave='#fffdf4', contra='#fff0c0'); P = plastico; W = P('#ffffff', .25, .6)
    a = vazio(None, (-2.5, 0, 0)); cilindro(1.15, .5, .12, W, a, (0, 0, .25)); cilindro(.85, .3, .1, P('#ff7a2e', .22, .8), a, (0, 0, .62)); st = vazio(a, (0, 0, 1.98)); placa([estrela(5, 1.08, .56, .2)], .5, .16, P('#ffd21f', .14, 1), st, encolhe=False); an_ = rosca(1.0, .05, P('#ffffff', .3, .3), a, (0, .1, 1.98), (math.pi / 2, 0, 0))
    b = vazio(None, (2.5, 0, 0)); caixa(2.5, 1.7, .3, .12, W, b, (0, 0, .15)); cs = []
    for i, c in enumerate(('#ff4d6d', '#2f86ff', '#22c17a')):
        g = vazio(b); caixa(2.0, .2, 1.3, .098, P('#ffffff', .25, .6), g); caixa(.62, .08, .62, .038, P(c, .2, .8), g, (-.55, -.1, .1), seg=4)
        for k, w in enumerate((.85, .65, .75)): caixa(w, .05, .1, .024, P('#cfd4de', .4, .2), g, (-.1 + w / 2, -.1, .32 - k * .22), seg=3)
        v = vazio(g, (.72, -.2, -.38)); cilindro(.27, .14, .06, P('#1fbf6b', .2, .8), v, rot=(math.pi / 2, 0, 0)); visto_reto(.5, .042, W, v, (0, -.11, 0)); cs.append((g, v))
    R = random.Random(2); conf = [caixa(.13, .03, .1, .012, P(('#ff4d6d', '#2f86ff', '#22c17a', '#a052ff', '#ffffff')[i % 5]), None, seg=2) for i in range(26)]; dirs = [(R.uniform(-2.6, 2.6), R.uniform(-2, 1), R.uniform(1.5, 5), R.random() * 6) for _ in conf]
    def an(t):
        pulo(a, t, .05, 1, 1.8, 5.2); st.scale = (mola(t, .3, 2, 5) * (1 + .12 * math.exp(-5 * max(0, t - 1.2)) * math.sin(16 * max(0, t - 1.2))),) * 3; st.rotation_euler = (0, 0, (1 - sai(rampa(t, .3, 1.5), 3)) * 7 + .3 * math.sin(t * 1.3)); st.location.z = 1.98 + .06 * math.sin(t * 2)
        k = rampa(t, 1.2, 1.85); an_.scale = (mix(.5, 1.75, sai(k, 3)) if 0 < k < 1 else 0,) * 3
        pulo(b, t, .2, 1, 1.8, 5.2); T0 = 2.15
        for i, (g, v) in enumerate(cs):
            base = 1.08 + (2 - i) * .0; ord_ = i; desce = suave(rampa(t, T0 + .1, T0 + .5)) if i else 0; pr = i - desce
            g.location = (.14 * pr, .02 + .42 * pr, 1.0 + .36 * pr); g.rotation_euler = (-.08, 0, -.12); g.scale = (1 - .06 * pr,) * 3; v.scale = (mola(t, 1.5, 2.6, 7) if i == 0 else .0001,) * 3
            if i == 0: u = rampa(t, T0 - .15, T0 + .22); g.location = (0, -.6 * u, 1.02 + 1.5 * entra(u, 2)); g.rotation_euler = (-.08, 0, -.12 + 3 * entra(u, 2)); g.scale = (1 - entra(rampa(u, .55, 1), 2),) * 3
        for c, (x, y, z, w) in zip(conf, dirs): u = max(0, t - T0 - .15); c.location = (2.5 + x * sai(u * 1.4, 2), -.8 + y * sai(u, 2), 2.5 + z * u - 4.5 * u * u + 0); c.rotation_euler = (w + u * 9, w + u * 6, 0); c.scale = ((1.0 if u > 0 else 0) * (1 - rampa(u, .9, 1.4)),) * 3
    s.move(an, a, st, an_, b, *[x for c in cs for x in c], *conf); s.move(lambda t: s.camera((mix(-1.2, 1.0, suave(t / s.dur)), mix(-11.8, -12.8, sai(t, 3)), 3.2), (0, 0, 2.1))); return s


def cena_pedir():
    """Você pede numa frase e os interruptores se ajeitam sozinhos."""
    s = Cena('pedir', 6, ('#00958a', '#c8f7ec'), '#3cc9b4', chave='#ffffff', contra='#d6fff6'); P = plastico; W = P('#ffffff', .18, .8)
    B = vazio(); w, h = 6.2, 1.12; g = s.janela('pedido', w, h, None, B, '#ffffff', .3, .5); placa([arredonda([(1.7, -.5), (2.7, -.5), (2.75, -1.0)], .08)], .26, .07, W, B, encolhe=False)
    T = []
    for i in range(5):
        q = vazio(None, (-3.5 + i * 1.75, -.5 + .0 * i, .62)); caixa(1.36, .5, .74, .249, P('#9db4b8', .3, .5), q); vd = caixa(1.38, .53, .76, .26, P('#22c25e', .2, .8), q); k = vazio(q); cilindro(.31, .34, .1, W, k, rot=(math.pi / 2, 0, 0)); T.append((q, vd, k, 3.0 + i * .22))
    o, e = orbe(None, .5); ar = [acacia((-8, 11, 0), 1.4, '#0f9a7a', '#0f4a4a', 3), acacia((8.4, 12, 0), 1.5, '#0f9a7a', '#0f4a4a', 5)]
    def an(t):
        k = mola(t, .05, 1.8, 5.2); B.scale = (k,) * 3; B.location = (.35, 0, 2.55 + .04 * math.sin(t * 1.7)); B.rotation_euler = (-.03, 0, .06 * math.sin(t * .8 - .6))
        for i, (q, vd, kn, a) in enumerate(T):
            q.scale = (mola(t, .4 + i * .09, 1.9, 5.5),) * 3; l = mola(t, a, 2.4, 7); x = suave(rampa(t, a, a + .16)); vd.scale = (x, x, x); kn.location = (mix(-.31, .31, l), -.2, 0); q.location.z = .62 + .32 * math.sin(math.pi * rampa(t, a, a + .32)); q.rotation_euler = (-.12, 0, 0)
        u = suave(rampa(t, 2.55, 2.9)); v = suave(rampa(t, 2.95, 4.05)); f = suave(rampa(t, 4.1, 4.7)); p = Vector((-3.55, -1.0, 2.75)).lerp(Vector((-3.9, -1.2, 1.75)), u).lerp(Vector((3.9, -1.2, 1.75)), v).lerp(Vector((3.75, -1.1, 2.1)), f); o.location = tuple(p + Vector((0, 0, .05 * math.sin(t * 2.4)))); pulo(o, t, .5); e.rotation_euler = (math.pi / 2, 0, t * 1.2 + v * 6)
    s.move(an, B, o, e, *[x for q in T for x in q[:3]]); s.move(lambda t: s.camera((mix(1.3, -.8, suave(t / s.dur)), mix(-13.4, -14.0, sai(t, 3)), 2.9), (0, 0, 2.25))); return s


def cena_fim():
    s = Cena('fim', 6.5, ('#e8452f', '#ff8a3a', '#ffd98c'), '#d9672f', chave='#fff2dc', contra='#ffc187', longe=40)
    sol = esfera(5.2, luz_mat('#fff1c2', 1.15), None, (0, 30, 3)); r, e = icone(esc=1.0)
    ar = [acacia((-5.4, 5, 0), 1.15, '#8a9a34', '#5d2f22', 1), acacia((5.9, 7, 0), 1.35, '#8a9a34', '#5d2f22', 2), acacia((-10.5, 14, 0), 1.6, '#a8903a', '#6d3a28', 3), acacia((11.5, 16, 0), 1.5, '#a8903a', '#6d3a28', 4)]
    def an(t):
        k = mola(t, .15, 1.3, 4.4); r.location = (0, 0, mix(6.5, 2.75, k) + .04 * math.sin(t * 1.5)); r.rotation_euler = (0, 0, (1 - k) * 3 + .08 * math.sin(t * .8) * (1 - rampa(t, 3, 5))); e.rotation_euler = (0, (1 - mola(t, .3, .8, 1.7)) * 8, 0); sol.location.z = mix(-2.5, 3.2, sai(t / 4, 2))
    s.move(an, r, e, sol)
    def arv(t):
        for i, a in enumerate(ar): a.scale = ((1.15, 1.35, 1.6, 1.5)[i] * mola(t, .1 + i * .12, 1.6, 5),) * 3
    s.move(arv, *ar); s.move(lambda t: s.camera((0, mix(-10.5, -13.8, sai(t / 2.2, 3)) - .05 * t, 2.2), (0, 0, 2.05))); return s


CENAS = dict(firula=cena_firula, savanna=cena_savanna, motor=cena_motor, ia=cena_ia, memoria=cena_memoria, dia=cena_dia, meet=cena_meet, bolinhas=cena_bolinhas, perfis=cena_perfis, depois=cena_depois, pedir=cena_pedir, fim=cena_fim)

if __name__ == '__main__':
    nome, pasta = sys.argv[1:3]; q = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 and sys.argv[3] != '-' else None
    c = CENAS[nome](); c.render(os.path.join(pasta, nome), q, int(sys.argv[4]) if len(sys.argv) > 4 else 1280, int(sys.argv[5]) if len(sys.argv) > 5 else 6)
