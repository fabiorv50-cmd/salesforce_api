import httpx

BASE_URL = "http://127.0.0.1:8000"
API_KEY = "minha_chave_secreta_salesforce_2026"  # Mesma chave definida em API_SECRET_KEY no .env
HEADERS = {"x-api-key": API_KEY}

with httpx.Client(base_url=BASE_URL, timeout=20.0) as client:
    # 1. Health check (sem chave)
    r_health = client.get("/health")
    print("1. Health Check:", r_health.status_code, r_health.json())

    # 2. Teste de bloqueio de segurança (deve retornar 401 ou 422 sem a chave)
    r_sem_chave = client.get("/leads")
    print("2. Bloqueio sem X-API-Key:", r_sem_chave.status_code)

    # 3. Criar/Atualizar Lead via API
    r_lead = client.post(
        "/leads",
        headers=HEADERS,
        json={
            "first_name": "Ricardo",
            "last_name": "Mendes",
            "company": "Fazenda Horizonte",
            "email": "ricardo.mendes@horizonteagro.com.br",
            "phone": "64999445566",
        },
    )
    print("3. POST /leads:", r_lead.status_code, r_lead.json())

    # 4. Criar Oportunidade via API
    r_opp = client.post(
        "/oportunidades",
        headers=HEADERS,
        json={
            "nome": "Lote Protecthor Maximus - Safrinha",
            "valor": 24800.00,
            "estagio": "Proposal/Price Quote",
        },
    )
    opp_data = r_opp.json()
    print("4. POST /oportunidades:", r_opp.status_code, opp_data)

    # 5. Avançar o estágio da Oportunidade para 'Closed Won'
    opp_id = opp_data["id"]
    r_patch = client.patch(
        f"/oportunidades/{opp_id}/estagio",
        headers=HEADERS,
        json={"novo_estagio": "Closed Won"},
    )
    print("5. PATCH /oportunidades (Closed Won):", r_patch.status_code, r_patch.json())

    # 6. Listar Oportunidades confirmadas no CRM
    r_list = client.get("/oportunidades?limite=3", headers=HEADERS)
    print("6. GET /oportunidades:", r_list.status_code, len(r_list.json()), "registros retornados")