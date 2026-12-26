import UnityPy, sys, json
from UnityPy.helpers.TypeTreeGenerator import TypeTreeGenerator
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from config import pasta_jogo
G=pasta_jogo() + "/Demon Turf_Data/Demon Turf/"
gen=TypeTreeGenerator("2021.3.0f1")
env=UnityPy.load(G+"Demon Turf_Data/resources.assets")
print(env.objects[0].assets_file.unity_version)
gen=TypeTreeGenerator(env.objects[0].assets_file.unity_version)
gen.load_il2cpp(open(G+"GameAssembly.dll","rb").read(), open(G+"Demon Turf_Data/il2cpp_data/Metadata/global-metadata.dat","rb").read())
env.typetree_generator=gen
for o in env.objects:
    if o.path_id==594:
        t=o.read_typetree()
        json.dump(t,open(sys.argv[1],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
        print(list(t.keys()))
