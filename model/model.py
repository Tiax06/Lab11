import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        stazioni = DAO.get_stazioni() #importo le stazioni dal DAO (dizionario di oggetti)
        tratte = DAO.get_tratte() #importo le tratte dal DAO (dizionario di oggetti)

        grafo = nx.Graph() #creo un grafo vuoto

        for id_tratta, tratta in tratte.items():
            if tratta.anno <= year:
                stazione1 = stazioni.get(tratta.id_stazione1)
                stazione2 = stazioni.get(tratta.id_stazione2)

                if stazione1 is not None and stazione2 is not None:
                    grafo.add_node(stazione1)
                    grafo.add_node(stazione2)
                    grafo.add_edge(stazione1,
                                   stazione2,
                                   id = id_tratta,
                                   distanza=tratta.distanza,
                                   tipo=tratta.tipo,
                                   durata=tratta.durata,
                                   anno=tratta.anno,
                                   )

        self.G = grafo


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        if self.G is None:
            return []
        else:
            lista = list(self.G.nodes())
            return lista

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        if self.G is None or node not in self.G:
            return 0
        else:
            lista = list(self.G.neighbors(node))
            return len(lista)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        if self.G is None:
            return 0
        else:
            num_comp = nx.number_connected_components(self.G)
            return num_comp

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

        # TODO
