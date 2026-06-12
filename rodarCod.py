import os
import subprocess
import time

programa = "b_sequencia.py"

comando = ["python", programa]

input_dir = "input"
output_dir = "output"

total = 0
corretos = 0

for arquivo in os.listdir(input_dir):

    input_path = os.path.join(input_dir, arquivo)
    output_path = os.path.join(output_dir, arquivo)

    if not os.path.isfile(output_path):
        print(f"[IGNORADO] Não existe output para {arquivo}")
        continue

    total += 1

    with open(input_path, "r", encoding="utf-8") as f:
        entrada = f.read()

    with open(output_path, "r", encoding="utf-8") as f:
        esperado = f.read().strip()

    try:

        inicio = time.perf_counter()

        resultado = subprocess.run(
            comando,
            input=entrada,
            text=True,
            capture_output=True,
            timeout=5
        )

        fim = time.perf_counter()

        tempo = fim - inicio

        obtido = resultado.stdout.strip()

        if obtido == esperado:
            #print(f"[OK] {arquivo} - {tempo:.6f}s")
            corretos += 1
        else:
            print(f"[ERRO] {arquivo} - {tempo:.6f}s")
            print("Esperado:")
            print(esperado)
            print("Obtido:")
            print(obtido)
            print("-" * 40)

    except subprocess.TimeoutExpired:
        print(f"[TIMEOUT] {arquivo}")

    except Exception as e:
        print(f"[FALHA] {arquivo}")
        print(e)

print("\n====================")
print(f"Passou: {corretos}/{total}")
print("====================")