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

        for id_tratta, tratta in tratte.items(): #itero sulle singole tratte
            if tratta.anno <= year: #condizione del testo (se l'anno è minore dell'anno selezionato)
                stazione1 = stazioni.get(tratta.id_stazione1) #mi trova il valore della stazione1 dentro il dizionario delle stazioni
                stazione2 = stazioni.get(tratta.id_stazione2) #mi trova il valore della stazione2 dentro il dizionario delle stazioni

                if stazione1 is not None and stazione2 is not None:
                    grafo.add_node(stazione1) #aggiungo il nodo stazione1
                    grafo.add_node(stazione2) #aggiungo il nodo stazione2
                    grafo.add_edge(stazione1,
                                   stazione2,
                                   id = id_tratta,
                                   distanza=tratta.distanza,
                                   tipo=tratta.tipo,
                                   durata=tratta.durata,
                                   anno=tratta.anno,
                                   ) #aggiungo l'arco tra stazione1 e stazione2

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
            return len(lista) #resituisce il numero di archi/collegamenti che quella stazione(che è un nodo) ha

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
            return num_comp #resittuisce il numero di stazioni collegate tra loro (non per forza in modo diretto)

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
        if start not in self.G: #se start(la stazione di partenza) non è nel grafo
            return []

        #metodo bfs e dfs
        albero_bfs = self.get_reachable_bfs_tree(start)
        albero_dfs = self.get_reachable_dfs_tree(start)
        #metodo iterativo
        lista_iterativa = self.get_reachable_iterative(start)

        #verifico che i tre metodi trovino lo stesso insieme di stazioni raggiungibili
        assert set(albero_bfs) == set(albero_dfs)
        assert set(albero_bfs) == set(lista_iterativa)

        return albero_bfs

    def get_reachable_bfs_tree(self, start): #costruisce un albero di visita (grafo a forma di albero che parte da un nodo iniziale(start) e include tutti i nodi raggiungibili da quel punto
        albero = nx.bfs_tree(self.G, start)
        return list(albero.nodes())[1:] #escludo la prima stazione(start)

    def get_reachable_dfs_tree(self, start): #costruisce un albero di visita (grafo a forma di albero che parte da un nodo iniziale(start) e include tutti i nodi raggiungibili da quel punto
        albero = nx.dfs_tree(self.G, start)
        return list(albero.nodes())[1:] #escludo la prima stazione(start)


    def get_reachable_iterative(self, start):
        analizzati = set()
        nodi_da_visitare = [start]
        risultato = [] #lista finale delle stazioni raggiungibili

        while nodi_da_visitare: #fin quando ci sono nodi da esplorare
            nodo = nodi_da_visitare.pop() #estrae l'ultimo inserito con .pop() e lo assegna a nodo

            if nodo not in analizzati: #se il nodo non è ancora stato analizzato
                analizzati.add(nodo)

                if nodo != start: #escludo la prima stazione(start)
                    risultato.append(nodo) 

                for vicino in self.G.neighbors(nodo): #guardo tutte le stazioni collegate direttamente a nodo e metto in coda quelle non ancora analizzate.
                    if vicino not in analizzati:
                        nodi_da_visitare.append(vicino)

        return risultato