import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.stazioni = []

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()
        tratte = DAO.read_all_stations_anno(year)
        self.G.add_edges_from(tratte)
        self.stazioni = list(self.G.nodes)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return self.stazioni

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        grado = len(list(self.G.neighbors(node)))
        #oppure grado = self.G.degree(node)
        return grado

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_recursive(start)

        return a

    def get_reachable_bfs_tree(self, start):
        albero = nx.bfs_tree(self.G, start)
        raggiungibili = list(albero.nodes())

        #nb: tolgo il nodo di partenza
        raggiungibili.remove(start)

        return raggiungibili

    def get_reachable_recursive(self, start):
        visitati = set()
        elenco_nodi = []

        #funzione ricorsiva interna
        def ricorsione(nodo):
            visitati.add(nodo)
            elenco_nodi.append(nodo)

            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)

        #faccio partire la ricorsione
        ricorsione(start)

        #nb: tolgo il nodo di partenza
        elenco_nodi.remove(start)

        return elenco_nodi
