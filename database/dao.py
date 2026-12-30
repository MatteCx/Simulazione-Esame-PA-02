from database.DB_connect import DBConnect
from model.genre import Genre
from model.track import Track


class DAO:

    @staticmethod
    def get_all_genres():
        conn = DBConnect.get_connection()
        if conn is None:
            return []
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT id, name
                FROM genre
                ORDER BY name ASC
                """
        cursor.execute(query)
        for row in cursor:
            result.append(Genre(id=row["id"], name=row["name"]))
        cursor.close()
        conn.close()
        return result

    # TODO: Implementare le query per ottenere i brani (nodi) e le coppie di brani (archi)
