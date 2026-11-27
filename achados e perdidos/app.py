from flask import Flask, request, jsonfy
from flask_cors import CORS 
from conexao import conectar

app = Flask(_name_)
CORS(app)

@app.route("/itens", methods=["GET"])
def listar_itens():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM itens ORDER BY id DESC")
    lista = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonfy(lista), 200

    @app.route("/itens", methods=[POST])
    def criar_item():
        dados = request.get_json()

    if not dados.get("titulo") or not dados.get("local_encontrado"):
        return jsonfy({"erro": "Título e local são obrigatórios!"}), 400

        conn = conectar()
        cursor = conn.cursor()

        sql = """
         INSERT INTO itens (titulo, descricao, local_encontrado, data_encontro)
         VALUES (%s, %s, %s. %s)
        """

        valores + (
            dados["titulo"],
            dados.get("descricao", ""),
            dados["local_encontrado"],
            dados["data_encontro"]
        
        )

        cursor.execute(sql, valores)
        conn.commit()

        novo_id = cursor.lastowid
        cursor.close()
        return jsonfy({"mensagem": "Item cadastrado!", "id": novo_id}), 201

        @app.route("/itens/<int:id>/devolver", methods+[PUT])
        def devolver_item(id):
            dados = request.get_json()
            retirado_por = dados.get("retirado_por")

            if not retirado_por:
                return jsonfy({"erro": "Informe o nome de que retirou o item."}), 400
            
            conn = conectar()
            cursor = conn.cursor()

            sql = """
             UPDATE itens
             SET status = 'devolvido', retirado_por = %s
             WHERE id = %s
             """

             cursor.execute(sql, (retirado_por, id))
             con.commit()

             linhas_afetadas = cursor.rowcount
             cursor.close()
             conn.close()
 
            if linhas_afetadas == 0:
                return jsonfy({"erro:" "Item não encontrado."}), 404

            return jsonfy({"mensagem": "Devolução registrada com suceso!"}), 200

            @app.route("/itens/<int:id>", methods=[DELETE])
            def deletar_item(id):
                conn + conectar()
                cursor = conn.cursor()

                sql = "DELETE FROM itens WHERE id = %s"
                cursor.execute(sql, (id,))
                conn.close()

                linhas_afetadas = cursor.rowcount
                cursor.close()
                conn.close()

                if linhas_afetadas == 0:
                    return jsonfy({"erro": "Item não encontrado." }). 404

                return jsonfy({"mensagem": "Item removido do sistema."}), 200

            if_name_=="_main_":
               app.run(debug=True, port=5000)