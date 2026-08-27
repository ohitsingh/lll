import json

with open('07_rag_evaluation/01_rag_evaluation.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = cell['source']
        for i, line in enumerate(source):
            if 'def la_target(inputs: str) -> dict:' in line:
                source[i] = line.replace('inputs: str', 'inputs: dict')
            elif 'return {"response":my_app[inputs["question"]]}' in line:
                source[i] = line.replace('my_app[inputs["question"]]', 'my_app(inputs["question"])')
            elif 'ls_target, ## Your AI System' in line:
                source[i] = line.replace('ls_target', 'la_target')
            elif 'evaluators=[correctness,complex]' in line:
                source[i] = line.replace('complex', 'consions')

with open('07_rag_evaluation/01_rag_evaluation.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
