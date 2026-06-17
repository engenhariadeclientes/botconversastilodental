   """
Importação BotConversa — Stilo Odonto
Pacientes excluídos: Dentista Responsável = Robson

Como usar:
  1. Abra um GitHub Codespace (ou qualquer Python 3.8+)
  2. pip install requests
  3. python importar_stilo_botconversa.py
"""

import re
import time
import requests

# ─── CONFIG ───────────────────────────────────────────────────────────────────
API_KEY = "7bed317c-e613-41b7-9889-3b29e82a0894"
BASE    = "https://backend.botconversa.com.br/api/v1/webhook"
HEADERS = {"api-key": API_KEY, "Content-Type": "application/json"}

# ─── PACIENTES (filtrados: sem Robson, sem Teste) ─────────────────────────────
PACIENTES = [
    {"nome": "Lucivania Cristina Soares da Silva", "telefone": "5547992276194", "email": "", "dentista": "Dra. Alzenira", "data_nascimento": "05/02/1980"},
    {"nome": "Marli Scalvin Custódio", "telefone": "5547991939392", "email": "", "dentista": "Dra. Andreia", "data_nascimento": "25/03/1969"},
    {"nome": "Alice de Nazaré Dias Ramos", "telefone": "5591984178010", "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": "04/10/1974"},
    {"nome": "Odoni Wolff", "telefone": "5547984610520", "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": "12/09/1951"},
    {"nome": "Tatiane Rolim Menezes", "telefone": "5547989008106", "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": "17/02/1978"},
    {"nome": "Maria Valmeri Pereira", "telefone": "5551998916961", "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": "30/01/1949"},
    {"nome": "Dorvalino Rechia Guarezi", "telefone": "5547334284865" , "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": "20/04/1945"},
    {"nome": "Adelina de Fatima Silva Santos", "telefone": "5547999090624", "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": "24/01/1959"},
    {"nome": "Angela Cubel Braga", "telefone": "5547997117375", "email": "angelacubelbraga123@gmail.com", "dentista": "Dra. Gabrielle", "data_nascimento": "06/06/1949"},
    {"nome": "Suzana Estbar Correa", "telefone": "5547999646093", "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": ""},
    {"nome": "Eliane de Oliveira Grabin", "telefone": "5545998040208", "email": "", "dentista": "Dra. Alzenira", "data_nascimento": "17/05/1984"},
    {"nome": "Manuela Ramos de Freitas", "telefone": "5598987021933", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "29/05/2017"},
    {"nome": "Sophia Riveiros Tramontin", "telefone": "5547999664150", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "08/07/2015"},
    {"nome": "Ismael Ribeiro Nascimento", "telefone": "5547992400358", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "05/01/2008"},
    {"nome": "Emiliana Rosa da Costa", "telefone": "5547999731745", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "08/03/1979"},
    {"nome": "Nilceia Batista da Silva", "telefone": "5547996580607", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "21/01/1979"},
    {"nome": "Erick Moreira de Lima", "telefone": "5547996958187", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "22/04/2010"},
    {"nome": "Myrella Oliveira", "telefone": "5549991289174", "email": "myrellaoliveira726@gmail.com", "dentista": "Dra. Alzenira", "data_nascimento": "22/12/2009"},
    {"nome": "Roseane Rubi Soares de Almeida", "telefone": "5547984861243", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "08/02/1991"},
    {"nome": "Simone Aparecida Desplanches", "telefone": "5547996053136", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "23/09/1986"},
    {"nome": "Stefanny Vieira da Silva", "telefone": "5547999875819", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "24/07/2002"},
    {"nome": "Carlos Eduardo Maestri Desplanches", "telefone": "5547996152276", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "07/11/2007"},
    {"nome": "Rodrigo Pereira Araújo", "telefone": "5547984094516", "email": "rodrigomrto1@gmail.com", "dentista": "Dra. Indianara", "data_nascimento": "14/08/1997"},
    {"nome": "Maria Izabel de Sousa", "telefone": "5547999061589", "email": "mariaizabel05@gmail.com", "dentista": "Dra. Gabrielle", "data_nascimento": "05/09/1957"},
    {"nome": "Ruth de Cassia Guetten", "telefone": "5547988073513", "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": "29/10/1976"},
    {"nome": "Fabricio Neves Souza", "telefone": "5547991519389", "email": "fabricioneves172@gmail.com", "dentista": "Dra. Indianara", "data_nascimento": "23/06/2005"},
    {"nome": "Luiz Roberto Lopes", "telefone": "5547997389635", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "24/06/1987"},
    {"nome": "Luana Jéssica da Silva", "telefone": "5547996795699", "email": "luanajeh2@gmail.com", "dentista": "Dra. Andreia", "data_nascimento": "02/08/1995"},
    {"nome": "Alan Iuri da Cunha", "telefone": "5547999118792", "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": "25/11/1980"},
    {"nome": "Alessandra Ramos Nascimento dos Santos", "telefone": "5547997670178", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "06/07/1982"},
    {"nome": "Abraão Lopes da Silva", "telefone": "5547996508066", "email": "dabraolopes@gmail.com", "dentista": "Dra. Indianara", "data_nascimento": "14/10/1983"},
    {"nome": "Esthefany Patricia Maiz Rodrigues", "telefone": "5547971559539", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "07/03/1996"},
    {"nome": "Camilli da Silva França", "telefone": "5547992710711", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "19/10/2011"},
    {"nome": "Cimara Nunes Gurjão", "telefone": "5547989243581", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "17/01/1984"},
    {"nome": "Denyze Coelho", "telefone": "5547984710607", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "08/11/1992"},
    {"nome": "Davi Bernardo Pacheco Ferreira Souza", "telefone": "5547999231172", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "18/03/2010"},
    {"nome": "Douglas Luiz do Nascimento Batalha", "telefone": "5547999028570", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "28/03/2006"},
    {"nome": "Fernanda Rodrigues dos Santos", "telefone": "5547992828535", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "18/08/1994"},
    {"nome": "Hellen Cristina Leao do Nascimento", "telefone": "5547999910937", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "10/05/1985"},
    {"nome": "Ingrid Lorrane Silva Lima Gonzaga", "telefone": "5547997771362", "email": "ranesilva02@gmail.com", "dentista": "Dra. Indianara", "data_nascimento": "16/10/2004"},
    {"nome": "Jasmine Vitoria Campos e Silva", "telefone": "5547997949164", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "21/04/2009"},
    {"nome": "Keven Kaua Santana de Almeida Santos", "telefone": "5539888496670", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "31/12/2007"},
    {"nome": "Leandro Tybucheski", "telefone": "5547996234585", "email": "leehtybucheski@hotmail.com", "dentista": "Dra. Indianara", "data_nascimento": "15/03/1986"},
    {"nome": "Luis Otavio da Silva Santos", "telefone": "5547988968379", "email": "wwwluisotavio2022@gmail.com", "dentista": "Dra. Indianara", "data_nascimento": "25/08/1995"},
    {"nome": "Luna Eduarda de Sousa Ferreira Araújo", "telefone": "5586995442137", "email": "lunaeduarda2910@gmail.com", "dentista": "Dra. Indianara", "data_nascimento": "22/06/2001"},
    {"nome": "Leia Maria Righetto Reganhan", "telefone": "5579890931640", "email": "leiarigighetto@hotmail.com", "dentista": "Dra. Indianara", "data_nascimento": "22/03/1967"},
    {"nome": "Larissa Cristina Santos Sousa", "telefone": "5547997053249", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "02/11/2008"},
    {"nome": "Mauricio Ivan Pimentel Lopes", "telefone": "5553999659136", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "11/06/2001"},
    {"nome": "Marcio da Silva", "telefone": "5522998992970", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "31/10/1975"},
    {"nome": "Mauricio Mendes Marinho", "telefone": "5547984911756", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "20/02/2007"},
    {"nome": "Marcelo Augusto Santana de Souza", "telefone": "5513998081004", "email": "marcelo.esc.307@gmail.com", "dentista": "Dra. Indianara", "data_nascimento": "19/01/2002"},
    {"nome": "Marcos Aurelio Acosta da Costa", "telefone": "5553984640487", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "20/03/1979"},
    {"nome": "Sued Othon Guimaraes da Silva", "telefone": "5547997275916", "email": "", "dentista": "Dra. Alzenira", "data_nascimento": "29/12/1991"},
    {"nome": "Tatiane do Socorro Queiros do Nascimento", "telefone": "5547989243581", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "08/09/1984"},
    {"nome": "Vitória Oliveira de Araujo", "telefone": "5555992123370", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "25/06/2009"},
    {"nome": "Vitória Kelly Cipriano da Silva", "telefone": "5583988848566", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "31/10/2002"},
    {"nome": "Caique do Nascimento Dantas", "telefone": "5511957346590", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "18/02/1994"},
    {"nome": "Beatriz Angela da Silva", "telefone": "5547919022401", "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": "01/06/1959"},
    {"nome": "Ruliane da Silva Trento", "telefone": "5547999078441", "email": "ruliane.st@gmail.com", "dentista": "Dra. Alzenira", "data_nascimento": "29/10/1985"},
    {"nome": "Pedro Edmar Rodrigues Meireles", "telefone": "5547997137638", "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": "29/06/1971"},
    {"nome": "Cleudiane Bessa dos Santos Marques", "telefone": "5591998361176", "email": "", "dentista": "Dra. Alzenira", "data_nascimento": "17/10/1989"},
    {"nome": "Alison Justino da Silva", "telefone": "5547996791247", "email": "", "dentista": "Dra. Alzenira", "data_nascimento": "29/08/1997"},
    {"nome": "Marizete de Freitas Noronha", "telefone": "5547997588186", "email": "", "dentista": "Dra. Andreia", "data_nascimento": "03/05/1983"},
    {"nome": "Wilzaluci Gomes dos Santos", "telefone": "5547999821553", "email": "lucis097310@gmail.com", "dentista": "Dra. Alzenira", "data_nascimento": "28/04/1982"},
    {"nome": "ISRAEL COSTA", "telefone": "5547992591575", "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": "11/11/1936"},
    {"nome": "Denilson Soares", "telefone": "5547991804009", "email": "denilsonsoarescorretor@gmail.com", "dentista": "Dra. Gabrielle", "data_nascimento": "05/04/1971"},
    {"nome": "Jonathas Nilson de Assunção", "telefone": "5591983074883", "email": "", "dentista": "Dra. Alzenira", "data_nascimento": "06/03/1990"},
    {"nome": "Eduardo Gabriel Dias Vinagre", "telefone": "5547991484068", "email": "", "dentista": "Dra. Gabrielle", "data_nascimento": "10/07/2002"},
    {"nome": "Maria Vittória Carneiro de França Claro", "telefone": "5567998445607", "email": "mariavitooriia2015@gmail.com", "dentista": "Dra. Andreia", "data_nascimento": "14/06/2002"},
    {"nome": "Erivaldo Pereira Ferreira", "telefone": "5547988569889", "email": "erivaldoeri92@gmail.com", "dentista": "Dra. Indianara", "data_nascimento": "03/09/1987"},
    {"nome": "Fernando Valentim Heidorn da Silva", "telefone": "5547997842684", "email": "", "dentista": "Dra. Andreia", "data_nascimento": "29/04/1993"},
    {"nome": "Clara Lorena dos Santos", "telefone": "5547999295687", "email": "", "dentista": "Dra. Alzenira", "data_nascimento": "25/08/2020"},
    {"nome": "Juliana Cola", "telefone": "5547988133026", "email": "julianacola1@gmail.com", "dentista": "Dra. Andreia", "data_nascimento": "02/08/1993"},
    {"nome": "Darley Andrade do Nascimento", "telefone": "5547989251347", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "12/03/1995"},
    {"nome": "Benicio Soares da Silva", "telefone": "5521997052733", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "28/10/2013"},
    {"nome": "Gabriel Rossi", "telefone": "5547992686108", "email": "rossi.gabb@gmail.com", "dentista": "Dra. Indianara", "data_nascimento": "13/04/2010"},
    {"nome": "Gabriel Ramon da Silva Melo", "telefone": "5547996795699", "email": "", "dentista": "Dra. Indianara", "data_nascimento": "03/04/2014"},
    {"nome": "Carlos Eduardo Fernando Brtito", "telefone": "5591985363607", "email": "carloseduardo20033105@gmail.com", "dentista": "Dra. Indianara", "data_nascimento": "31/05/2003"},
]

# ─── FUNÇÕES ──────────────────────────────────────────────────────────────────
def buscar_campos():
    r = requests.get(f"{BASE}/custom_fields/", headers=HEADERS, timeout=10)
    data = r.json() if r.status_code == 200 else []
    if isinstance(data, dict):
        data = data.get("results", [])
    campos = {}
    for c in data:
        key = c.get("key") or c.get("name") or ""
        campos[key] = str(c["id"])
    print(f"  Campos encontrados: {list(campos.keys())}")
    return campos

def buscar_ou_criar(telefone, nome):
    # Busca por telefone
    r = requests.get(f"{BASE}/subscriber/get_by_phone/{telefone}/", headers=HEADERS, timeout=10)
    if r.status_code == 200:
        return str(r.json().get("id")), "existente"
    # Cria novo
    partes = nome.strip().split()
    payload = {
        "phone": "+" + telefone,
        "first_name": partes[0],
        "last_name": " ".join(partes[1:]) if len(partes) > 1 else ""
    }
    r = requests.post(f"{BASE}/subscriber/", headers=HEADERS, json=payload, timeout=10)
    if r.status_code in (200, 201):
        return str(r.json().get("id")), "criado"
    print(f"    ⚠️  Erro ao criar {nome}: {r.status_code} {r.text[:120]}")
    return None, "erro"

def atualizar_campo(sub_id, campo_id, valor):
    r = requests.post(
        f"{BASE}/subscriber/{sub_id}/custom_fields/{campo_id}/",
        headers=HEADERS, json={"value": str(valor)}, timeout=10
    )
    return r.status_code in (200, 201)

# ─── EXECUÇÃO ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  BotConversa Import — Stilo Odonto")
    print("=" * 55)

    print("\n📋 Buscando campos personalizados...")
    campos = buscar_campos()

    # Mapeia os campos que existem na conta
    campo_dentista  = campos.get("Dentista responsável")
    campo_nasc      = None  # campo nao existe nesta conta

    if not campo_dentista:
        print("  ⚠️  Campo 'dentista' não encontrado. Campos disponíveis:", list(campos.keys()))
    if not campo_nasc:
        print("  ⚠️  Campo 'data_nascimento' não encontrado. Campos disponíveis:", list(campos.keys()))

    print(f"\n🚀 Iniciando importação de {len(PACIENTES)} pacientes...\n")

    ok = erro = pulado = 0

    for i, p in enumerate(PACIENTES, 1):
        nome = p["nome"]
        tel  = p["telefone"]

        if not tel:
            print(f"  [{i:03d}] ⏭️  {nome} — sem telefone, pulado")
            pulado += 1
            continue

        sub_id, status = buscar_ou_criar(tel, nome)

        if not sub_id:
            erro += 1
            continue

        # Atualiza campos personalizados
        campos_atualizados = []

        campo_perfil = campos.get("perfil_paciente")
        if campo_perfil:
            atualizar_campo(sub_id, campo_perfil, "tratamento em andamento")
            campos_atualizados.append("perfil_paciente")

        if campo_dentista and p.get("dentista"):
            atualizar_campo(sub_id, campo_dentista, p["dentista"])
            campos_atualizados.append("dentista")

        if campo_nasc and p.get("data_nascimento"):
            atualizar_campo(sub_id, campo_nasc, p["data_nascimento"])
            campos_atualizados.append("nasc")

        print(f"  [{i:03d}] ✅ {nome} ({status}) — campos: {', '.join(campos_atualizados) or 'nenhum'}")
        ok += 1
        time.sleep(0.3)  # respeita rate limit

    print(f"\n{'='*55}")
    print(f"  ✅ Sucesso:  {ok}")
    print(f"  ❌ Erro:     {erro}")
    print(f"  ⏭️  Pulados: {pulado}")
    print(f"{'='*55}")
