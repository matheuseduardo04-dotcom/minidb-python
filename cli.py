from minidb import Database


AJUDA = """
Comandos disponiveis:
  SET <chave> <valor>   Insere ou atualiza um par (em memoria)
  GET <chave>           Mostra o valor de uma chave
  DEL <chave>           Remove uma chave (em memoria)
  LIST                  Lista todos os pares
  CLEAR                 Apaga todos os dados (em memoria)
  SAVE                  Grava as alteracoes no arquivo
  DISCARD               Desfaz alteracoes locais nao salvas
  RELOAD                Recarrega do disco (use quando outro app alterou o arquivo)
  HELP                  Mostra esta ajuda
  EXIT                  Sai do programa

Obs.: SET, DEL e CLEAR alteram apenas a memoria.
Use SAVE para persistir no disco. O prompt mostra * quando ha pendencias.
"""


def executar(db, linha):
    partes = linha.strip().split(maxsplit=2)
    if not partes:
        return True

    comando = partes[0].upper()

    if comando == "EXIT":
        if db.dirty:
            resposta = input("Ha alteracoes nao salvas. Sair mesmo assim? (s/N): ").strip().lower()
            if resposta != "s":
                return True
        print("Ate logo!")
        return False

    if comando == "HELP":
        print(AJUDA)

    elif comando == "SET":
        if len(partes) < 3:
            print("Uso: SET <chave> <valor>")
        else:
            _, chave, valor = partes
            db.set(chave, valor)
            print(f"OK ({chave} = {valor})  [pendente: use SAVE]")

    elif comando == "GET":
        if len(partes) < 2:
            print("Uso: GET <chave>")
        else:
            valor = db.get(partes[1])
            if valor is None:
                print("(chave nao encontrada)")
            else:
                print(valor)

    elif comando == "DEL":
        if len(partes) < 2:
            print("Uso: DEL <chave>")
        else:
            removeu = db.delete(partes[1])
            if removeu:
                print("OK  [pendente: use SAVE]")
            else:
                print("(chave nao encontrada)")

    elif comando == "LIST":
        if len(db) == 0:
            print("(banco vazio)")
        else:
            for chave, valor in db.list_all():
                print(f"  {chave} = {valor}")
            print(f"Total: {len(db)} registro(s)")

    elif comando == "CLEAR":
        confirma = input("Tem certeza? Isso apaga TUDO da memoria. (s/N): ").strip().lower()
        if confirma == "s":
            db.clear()
            print("Memoria zerada.  [pendente: use SAVE]")
        else:
            print("Cancelado.")

    elif comando == "SAVE":
        if not db.dirty:
            print("(nada a salvar)")
        else:
            db.save()
            print(f"Salvo em '{db.arquivo}'.")

    elif comando == "DISCARD":
        if not db.dirty:
            print("(nada a descartar)")
        else:
            db.discard()
            print("Alteracoes descartadas. Recarregado do disco.")

    elif comando == "RELOAD":
        if db.dirty:
            confirma = input("Voce tem alteracoes nao salvas. Recarregar mesmo assim? (s/N): ").strip().lower()
            if confirma != "s":
                print("Cancelado.")
                return True
        db.discard()
        print(f"Recarregado do disco. {len(db)} registro(s).")

    else:
        print(f"Comando desconhecido: {comando}. Digite HELP.")

    return True


def main():
    db = Database("dados.db")
    print("MiniDB pronto. Digite HELP para ver os comandos.")
    print(f"({len(db)} registro(s) carregado(s) de '{db.arquivo}')\n")

    while True:
        try:
            prompt = "minidb\001\033[1;38;2;0;122;255m\002*\001\033[0m\002> " if db.dirty else "minidb> "
            linha = input(prompt)
        except (EOFError, KeyboardInterrupt):
            print()
            if db.dirty:
                resposta = input("Ha alteracoes nao salvas. Sair mesmo assim? (s/N): ").strip().lower()
                if resposta != "s":
                    continue
            print("Ate logo!")
            break

        if not executar(db, linha):
            break


if __name__ == "__main__":
    main()
