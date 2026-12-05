from database.DB_connect import DBConnect
from model.station import Station

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def read_all_stations_anno(anno):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT t.id_stazione1, s1.nome AS nome1,
                    t.id_stazione2, s2.nome AS nome2
                    FROM tratta t
                    JOIN stazione s1 ON t.id_stazione1 = s1.id
                    JOIN stazione s2 ON t.id_stazione2 = s2.id
                    WHERE t.anno <= %s"""
        cursor.execute(query, (anno,))

        result = set()
        for row in cursor:
            stazione1 = Station(row["id_stazione1"], row["nome1"])
            stazione2 = Station(row["id_stazione2"], row["nome2"])

            result.add((stazione1, stazione2))

        cursor.close()
        conn.close()

        return result


