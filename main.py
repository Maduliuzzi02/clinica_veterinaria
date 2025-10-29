from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Dono, Pet, Veterinario, Consulta, Exame, Pagamento, Medicamento, Estoque

engine = create_engine("sqlite:///clinica_vet.db", echo=True)

# Cria as tabelas no banco
Base.metadata.create_all(engine)

# Cria uma sessão para interagir com o banco
Session = sessionmaker(bind=engine)
session = Session()

# Criando um dono
dono1 = Dono(nome="Maria Santos", telefone="81999999999", email="maria@email.com")

# Criando um pet
pet1 = Pet(nome="Cristal", especie="Cachorro", raca="Pitbull", idade=8, dono=dono1)

# Criando um veterinário
vet1 = Veterinario(nome="Dr. João Silva", crmv="CRMV-12345", especialidade="Clínico Geral")

# Criando um exame
exame1 = Exame(nome="Exame de sangue", preco=120.00)
pet1.exames.append(exame1)

# Criando um pagamento
pag1 = Pagamento(valor=200.00, metodo="Cartão", status="Pago")

# Criando uma consulta
consulta1 = Consulta(data="2025-10-28", motivo="Consulta de rotina", pet=pet1, veterinario=vet1, pagamento=pag1)

# Adicionando tudo na sessão
session.add_all([dono1, pet1, vet1, exame1, pag1, consulta1])

# Salvando no banco
session.commit()

print("✅ Banco de dados criado e dados inseridos com sucesso!")
