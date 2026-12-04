from database.DB_connect import DBConnect

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def read_all_stations():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM authors"""
        cursor.execute(query)

        result = []
        for row in cursor:
            a = Author(**row)  #Author(row["author_id"], row["name"])
            result.append(a)

        return result


