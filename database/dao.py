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

    @staticmethod
    def get_nodes(genere, min_durata):
        conn = DBConnect.get_connection()
        if conn is None:
            return []
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                    select t.id as id, t.name as name, t.album_id as album, t.milliseconds as duration
                    from track t 
                    where t.genre_id  = %s and t.milliseconds >= %s
                """
        cursor.execute(query, (genere, min_durata))
        for row in cursor.fetchall():
            result.append(Track(row["id"], row["name"], row["album"], row["duration"]))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_edges(genere, min_durata):
        conn = DBConnect.get_connection()
        if conn is None:
            return []
        cursor = conn.cursor(dictionary=True)
        query = """
                    with base as (select t.id as id, t.name as name, t.album_id as album, p.playlist_id , t.milliseconds as duration
                                    from track t inner join playlist_track p on(p.track_id = t.id)
                                    where t.genre_id  = %s and t.milliseconds >= %s)
                    select b1.id as id1, b2.id as id2, (abs(b1.duration - b2.duration) / 1000.0) as weight
                    from base b1, base b2
                    where b1.album <> b2.album and b1.playlist_id = b2.playlist_id
                    group by b1.id, b2.id
                    having count(distinct b1.playlist_id) >= 3 
                """
        cursor.execute(query, (genere, min_durata))
        result = cursor.fetchall() #Le doppie coppie possono facilmente essere gestite dal grafo
        cursor.close()
        conn.close()
        return result