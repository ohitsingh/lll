import json

with open('07_rag_evaluation/01_rag_evaluation.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = cell['source']
        for i, line in enumerate(source):
            if 'def consions(outputs: dict,refrence_outputs:dict)-> bool:' in line:
                source[i] = line.replace('def consions(outputs: dict,refrence_outputs:dict)-> bool:', 'def consions(inputs: dict, outputs: dict, reference_outputs: dict) -> bool:')
            elif 'return int(len(outputs["response"]) < 2* len(refrence_outputs["answer"]))' in line:
                source[i] = line.replace('refrence_outputs["answer"]', 'reference_outputs["answer"]')

with open('07_rag_evaluation/01_rag_evaluation.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
