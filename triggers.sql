CREATE TRIGGER log_insercao_pet
AFTER INSERT ON pets
BEGIN
  INSERT INTO log_acoes (acao, data_acao)
  VALUES ('Novo pet cadastrado', date('now'));
END;

CREATE TRIGGER log_consulta
AFTER INSERT ON consultas
BEGIN
  INSERT INTO log_acoes (acao, data_acao)
  VALUES ('Nova consulta registrada', date('now'));
END;

CREATE TRIGGER atualizar_estoque
AFTER UPDATE ON estoque
BEGIN
  INSERT INTO log_acoes (acao, data_acao)
  VALUES ('Estoque atualizado', date('now'));
END;
