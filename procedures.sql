DELIMITER //

CREATE PROCEDURE listar_pets()
BEGIN
  SELECT * FROM pets;
END //

CREATE PROCEDURE inserir_veterinario(
  IN nome_vet VARCHAR(100),
  IN crmv_vet VARCHAR(50),
  IN especialidade_vet VARCHAR(100)
)
BEGIN
  INSERT INTO veterinarios (nome, crmv, especialidade)
  VALUES (nome_vet, crmv_vet, especialidade_vet);
END //

CREATE PROCEDURE atualizar_pagamento(
  IN id_pag INT,
  IN novo_status VARCHAR(20)
)
BEGIN
  UPDATE pagamentos SET status = novo_status WHERE id = id_pag;
END //

CREATE PROCEDURE deletar_exame(
  IN id_exame INT
)
BEGIN
  DELETE FROM exames WHERE id = id_exame;
END //

DELIMITER ;