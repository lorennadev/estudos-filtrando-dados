import json
import os

def load_parameters(json_path):
    """Carrega os parâmetros do arquivo JSON."""
    with open(json_path, "r") as f:
        return json.load(f)

def execute_query(query_path):
    """Simula a execução de uma query SQL."""
    with open(query_path, "r") as f:
        query = f.read()
        print(f"Executando query:\n{query}")

def main():
    # Caminhos dos arquivos
    json_path = os.path.join("parameter", "tb_json.json")
    query1_path = os.path.join("queries", "query1.sql")
    query2_path = os.path.join("queries", "query2.sql")

    # Carregar parâmetros
    parameters = load_parameters(json_path)
    print("Parâmetros carregados:", parameters)

    # Executar queries
    execute_query(query1_path)
    execute_query(query2_path)

if __name__ == "__main__":
    main()