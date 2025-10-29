from sqlalchemy import Column, Integer, String, Date, Float, ForeignKey, Table
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

# Tabela associativa para relacionamento N:N entre Pets e Exames
pet_exame = Table(
    'pet_exame',
    Base.metadata,
    Column('pet_id', Integer, ForeignKey('pets.id')),
    Column('exame_id', Integer, ForeignKey('exames.id'))
)

class Dono(Base):
    __tablename__ = 'donos'
    id = Column(Integer, primary_key=True)
    nome = Column(String(100))
    telefone = Column(String(20))
    email = Column(String(100))

    pets = relationship("Pet", back_populates="dono")

class Pet(Base):
    __tablename__ = 'pets'
    id = Column(Integer, primary_key=True)
    nome = Column(String(100))
    especie = Column(String(50))
    raca = Column(String(50))
    idade = Column(Integer)
    dono_id = Column(Integer, ForeignKey('donos.id'))

    dono = relationship("Dono", back_populates="pets")
    consultas = relationship("Consulta", back_populates="pet")
    exames = relationship("Exame", secondary=pet_exame, back_populates="pets")

class Veterinario(Base):
    __tablename__ = 'veterinarios'
    id = Column(Integer, primary_key=True)
    nome = Column(String(100))
    crmv = Column(String(50), unique=True)
    especialidade = Column(String(100))

    consultas = relationship("Consulta", back_populates="veterinario")

class Consulta(Base):
    __tablename__ = 'consultas'
    id = Column(Integer, primary_key=True)
    data = Column(Date)
    motivo = Column(String(200))
    pet_id = Column(Integer, ForeignKey('pets.id'))
    veterinario_id = Column(Integer, ForeignKey('veterinarios.id'))
    pagamento_id = Column(Integer, ForeignKey('pagamentos.id'))

    pet = relationship("Pet", back_populates="consultas")
    veterinario = relationship("Veterinario", back_populates="consultas")
    pagamento = relationship("Pagamento", back_populates="consulta")

class Exame(Base):
    __tablename__ = 'exames'
    id = Column(Integer, primary_key=True)
    nome = Column(String(100))
    preco = Column(Float)

    pets = relationship("Pet", secondary=pet_exame, back_populates="exames")

class Pagamento(Base):
    __tablename__ = 'pagamentos'
    id = Column(Integer, primary_key=True)
    valor = Column(Float)
    metodo = Column(String(50))
    status = Column(String(20))

    consulta = relationship("Consulta", back_populates="pagamento")

class Medicamento(Base):
    __tablename__ = 'medicamentos'
    id = Column(Integer, primary_key=True)
    nome = Column(String(100))
    dosagem = Column(String(50))
    preco = Column(Float)

class Estoque(Base):
    __tablename__ = 'estoque'
    id = Column(Integer, primary_key=True)
    medicamento_id = Column(Integer, ForeignKey('medicamentos.id'))
    quantidade = Column(Integer)
    data_atualizacao = Column(Date)

class LogAcoes(Base):
    __tablename__ = 'log_acoes'
    id = Column(Integer, primary_key=True)
    acao = Column(String(200))
    data_acao = Column(Date)