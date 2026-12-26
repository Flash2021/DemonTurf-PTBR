# Leitura/gravação do Fleece.Story em resources.assets de cada jogo (Demon Turf, Neon Splash, Tower)
import UnityPy, json, sys, glob, os
from TypeTreeGeneratorAPI import TypeTreeGenerator
from UnityPy.helpers.TypeTreeNode import TypeTreeNode

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import pasta_jogo, RAIZ
BASE = pasta_jogo() + "/Demon Turf_Data/"
JOGOS = {"dt": BASE + "Demon Turf", "ns": BASE + "Demon Turf Neon Splash", "tw": BASE + "Demon Turf Tower"}

def pasta_data(gdir):
    return [d for d in glob.glob(gdir + "/*_Data")][0]

def metadata(gdir):
    """global-metadata.dat ORIGINAL: o do backup (o do jogo pode estar traduzido)."""
    j = [k for k, v in JOGOS.items() if v == gdir][0]
    bk = os.path.join(RAIZ, 'backup', j, 'il2cpp_data', 'Metadata', 'global-metadata.dat')
    return bk if os.path.exists(bk) else pasta_data(gdir) + "/il2cpp_data/Metadata/global-metadata.dat"

def gerador(gdir):
    g = TypeTreeGenerator("2019.4.26f1")
    g.load_il2cpp(open(gdir + "/GameAssembly.dll", "rb").read(), open(metadata(gdir), "rb").read())
    return g

def nos(g, asm, full):
    js = json.loads(g.get_nodes_as_json(asm, full))
    root = None; st = []
    for n in js:
        nd = TypeTreeNode(m_Level=n['m_Level'], m_Type=n['m_Type'], m_Name=n['m_Name'], m_ByteSize=0, m_Version=0, m_MetaFlag=n['m_MetaFlag'])
        while st and st[-1].m_Level >= nd.m_Level: st.pop()
        if st: st[-1].m_Children.append(nd)
        else: root = nd
        st.append(nd)
    return root

def abre(jogo, arquivo=None):
    """Retorna (env, obj, arvore, nos) do Story do jogo."""
    gdir = JOGOS[jogo]
    arquivo = arquivo or pasta_data(gdir) + "/resources.assets"
    env = UnityPy.load(arquivo)
    nd = nos(gerador(gdir), 'Assembly-CSharp-firstpass', 'Fleece.Story')
    PID = {'dt': 594, 'ns': 603, 'tw': 603}
    for o in env.objects:
        if o.type.name == 'MonoBehaviour' and o.path_id == PID[jogo]:
            t = o.read_typetree(nd)
            if t.get('m_Name', '').endswith('Story') and 'passages' in t:
                return env, o, t, nd
    for o in env.objects:
        if o.type.name != 'MonoBehaviour': continue
        try: ms = o.read(check_read=False).m_Script.read()
        except Exception: continue
        if ms.m_ClassName == 'Story' and ms.m_Namespace == 'Fleece':
            return env, o, o.read_typetree(nd), nd
    raise SystemExit('Story não encontrado')

if __name__ == '__main__':
    jogo, saida = sys.argv[1], sys.argv[2]
    env, o, t, nd = abre(jogo)
    json.dump(t, open(saida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    raw = o.get_raw_data(); o.save_typetree(t, nd)
    print(jogo, o.path_id, len(t['passages']), 'ida e volta igual:', o.get_raw_data() == raw)
