#///////////////////////////LIMITES DO TABULEIRO////////////////////////////////

max_valid_columns=['a','b','c','d','e','f','g','h','i','j']
max_valid_lines=list(range(1,11))

#/////////////////////////////////POSIÇÕES//////////////////////////////////////

#//////////////////////////////////BAIXO NÍVEL//////////////////////////////////

def cria_posicao(col,line):
    """
    Recebe uma coluna e uma linha, verifica a sua validade, e devolve o TAD posição correspondente.
    O TAD posição é representado por um tuplo da coluna e da linha da posição.
    
    Parâmetros:
        col (str): letra minúscula correspondente à coluna da posição, tem de pertencer às primeiras 10 do alfabeto
        line (int): inteiro correspondente à linha da posição, tem de pertencer ao intervalo [1,10]

    Devolve:
        tuple: tuplo correspondente ao TAD posição
        
    Exceções:
        ValueError: Levantada caso col não seja uma letra minúscula das primeiras 10 do alfabeto ou caso line não seja
        um inteiro entre 1 e 10 inclusive"""

    if col not in max_valid_columns or line not in max_valid_lines or not isinstance(line,int):
        raise ValueError("cria_posicao: argumentos invalidos")
    return (col,line)

def obtem_pos_col(pos):
    """
    Recebe uma posição e devolve a coluna correspondente
    
    Parâmetros:
        pos(tuple): tuplo correspondente ao TAD posição

    Devolve:
        str: coluna da posição pos"""
    
    return pos[0]

def obtem_pos_lin(pos):
    """
    Recebe uma posição e devolve a linha correspondente
    
    Parâmetros:
        pos(tuple): tuplo correspondente ao TAD posição

    Devolve:
        int: linha da posição pos"""
    return pos[1]

def eh_posicao(pos):
    """
    Recebe um argumento pos, e verifica se corresponde a um TAD posição como definido anteriormente. Devolve um bool correspondente
    ao resultado da verificação.
    
    Parâmetros:
        pos (universal): argumento que será verificado.

    Devolve:
        bool: True caso pos seja uma posição, False caso contrário"""

    if not isinstance(pos,tuple) or len(pos)!=2:
        return False
    col = obtem_pos_col(pos)
    line = obtem_pos_lin(pos)
    if col not in max_valid_columns or line not in max_valid_lines or not isinstance(line,int):
        return False
    return True

def posicoes_iguais(pos1,pos2):
    """
    Recebe dois argumentos e verifica se correspondem a TAD's posição iguais. Devolve um bool correspondente
    ao resultado da verificação.
    
    Parâmetros:
        pos1 (universal): argumento que será verificado.
        pos2 (universal): argumento que será verificado.

    Devolve:
        bool: True caso pos1 e pos2 sejam posições iguais, False caso contrário"""

    if eh_posicao(pos1) and pos1==pos2:
        return True
    return False

def posicao_para_str(pos):
    """
    Recebe uma posição e devolve a string correspondente.
    
    Parâmetros:
        pos (TAD posição): posição

    Devolve:
        str: Representação da posição em string"""
    col = obtem_pos_col(pos)
    lin = str(obtem_pos_lin(pos))
    return col+lin

def str_para_posicao(string):
    """
    Recebe uma posição e devolve a string correspondente.
    
    Parâmetros:
        string (str): Representação da posição em string

    Devolve:
        TAD posição: posição"""
    col = string[0]
    lin= int(string[1:])
    return cria_posicao(col,lin)

#///////////////////////////////////ALTO NÍVEL//////////////////////////////////

def cria_orbitas(n):
    """
    Recebe um inteiro correspondente ao número de órbitas e devolve uma lista que contém as posições pertencentes às órbitas de 1 até n num
    tabuleiro com n órbitas.
    
    Parâmetros:
        n (int): número de órbitas

    Devolve:
        list(list(pos,pos,pos,...),list(pos,pos,pos,...),...): Lista de listas, em que cada sublista representa uma órbita e contém
        as posições dessa órbita"""
    
    valid_columns=max_valid_columns[:2*n]
    valid_lines=max_valid_lines[:2*n]
    
    halfpoint=(len(valid_columns)-1)//2 
    orbits=[]

    for orbit in range (n):
        orbits.append([])
        columns = valid_columns[halfpoint-orbit:halfpoint+orbit+2]    
        lines = valid_lines[halfpoint-orbit:halfpoint+orbit+2]

        col_offset,line_offset=1,0
        col_idx=0
        line_idx=0
        posicoes_por_orbita=orbit*8+4
        while len(orbits[orbit])<(posicoes_por_orbita):
            i=0
            while i < len(lines)-1:
                orbits[orbit].append(cria_posicao(columns[col_idx],lines[line_idx]))
                col_idx+=col_offset
                line_idx+=line_offset
                i+=1
            col_offset,line_offset=-line_offset,col_offset

    return orbits

def eh_posicao_valida(pos, n):
    """
    Recebe um argumento pos e um inteiro n, e verifica se pos é uma posição válida num tabuleiro com n órbitas. Devolve um bool
    correspondente ao resultado da verificação.
    
    Parâmetros:
        pos (TAD posição): posição que será verificada.
        n (int): número de órbitas

    Devolve:
        bool: True caso pos seja uma posição num tabuleiro de n órbitas, False caso contrário"""
    
    if not eh_posicao(pos):
        return False
    
    col = obtem_pos_col(pos)
    line = obtem_pos_lin(pos)

    valid_columns=max_valid_columns[:2*n]
    valid_lines=max_valid_lines[:2*n]

    if col in valid_columns and line in valid_lines and isinstance(line,int):
        return True
    return False

def obtem_orbita_posicao(pos, n):
    """
    Recebe uma posição pos e um inteiro n, verifica a que órbita entre 1 e n pertence, e devolve um inteiro correspondente a
    (número da órbita)-1, para ser usado como índice da lista devolvida pela função cria_orbitas(n)
    
    Parâmetros:
        pos (TAD posição): posição.
        n (int): número de órbitas.

    Devolve:
        int: (Número da órbita de pos)-1"""
    
    valid_columns=max_valid_columns[:2*n]
    valid_lines=max_valid_lines[:2*n]

    col=obtem_pos_col(pos)
    line=obtem_pos_lin(pos)
    for orbit in range(n):
        halfpoint=(len(valid_columns)-1)//2
        
        columns = valid_columns[halfpoint-orbit:halfpoint+orbit+2]
        lines = valid_lines[halfpoint-orbit:halfpoint+orbit+2]

        if col in columns and line in lines:
            return orbit

def obtem_posicoes_adjacentes(pos, n, d):
    """
    Recebe uma posição pos, um inteiro n e um bool d, e devolve as posições adjacentes à posição pos num tabuleiro com n órbitas.
    Se d for False, devolve apenas as adjacentes ortogonais, caso contrário devolve todas as adjacentes.
    
    Parâmetros:
        pos (TAD posição): posição que será verificada.
        n (int): número de órbitas
        d (bool): Indica se serão devolvidas só as posições adjacentes ortogonais ou também as diagonais

    Devolve:
        tuple: tuplo das posições adjacentes, ordenadas em sentido horário"""
    
    col = obtem_pos_col(pos)
    line = obtem_pos_lin(pos)

    valid_columns=max_valid_columns[:2*n]
    valid_lines=max_valid_lines[:2*n]

    col_idx=valid_columns.index(col)

    pos_adj = [[col_idx,line-1],[col_idx+1,line-1],[col_idx+1,line],[col_idx+1,line+1],\
               [col_idx,line+1],[col_idx-1,line+1],[col_idx-1,line],[col_idx-1,line-1]]
    
    pos_adj_valid=[cria_posicao(valid_columns[pos[0]],pos[1]) for pos in pos_adj[0::2-d] if pos[0] in range(len(valid_columns))\
                    and pos[1] in valid_lines]
    
    return tuple(pos_adj_valid)

def ordena_posicoes(tup, n):
    """
    Recebe um tuplo de posições tup e um inteiro n, e ordena as posições do tuplo da menor órbita para a maior, da esquerda
    para a direita, de cima para baixo. Devolve um tuplo com as posições ordenadas.
    
    Parâmetros:
        tup (tuple): tuplo de posições que vão ser ordenadas.
        n (int): número de órbitas

    Devolve:
        tuple: tuplo das posições ordenadas"""
    
    valid_columns=max_valid_columns[:2*n]
    valid_lines=max_valid_lines[:2*n]
    
    ord_pos=()

    for orbit in range(n):
        halfpoint=(len(valid_columns)-1)//2
        
        columns = valid_columns[halfpoint-orbit:halfpoint+orbit+2]
        
        lines = valid_lines[halfpoint-orbit:halfpoint+orbit+2]
        
        for line_idx in range(len(lines)):
            if line_idx == 0 or line_idx == len(lines)-1:
                for col in columns:
                    pos=cria_posicao(col,lines[line_idx])
                    if pos in tup:
                        ord_pos+=(pos,)
            else:
                for col in [columns[0],columns[-1]]:
                    pos=cria_posicao(col,lines[line_idx])
                    if pos in tup:
                        ord_pos+=(pos,)
    return ord_pos

#//////////////////////////////////PEDRAS///////////////////////////////////////

#//////////////////////////////////BAIXO NÍVEL//////////////////////////////////
def cria_pedra_branca():
    """
    Devolve o TAD pedra correspondente a uma pedra branca.
    O TAD pedra é representado por uma string: 'X' para uma preta, 'O' para uma branca e ' ' para uma neutra

    Devolve:
        str: Pedra Branca
    """
        
    return "O"

def cria_pedra_preta():
    """
    Devolve o TAD pedra correspondente a uma pedra preta.
    O TAD pedra é representado por uma string: 'X' para uma preta, 'O' para uma branca e ' ' para uma neutra

    Devolve:
        str: Pedra Preta.
    """
    return "X"

def cria_pedra_neutra():
    """
    Devolve o TAD pedra correspondente a uma pedra neutra.
    O TAD pedra é representado por uma string: 'X' para uma preta, 'O' para uma branca e ' ' para uma neutra

    Devolve:
        str: Pedra neutra.
    """
    return " "

def eh_pedra(p):
    """
    Recebe um argumento p, e verifica se corresponde a um TAD pedra como definido anteriormente. Devolve um bool correspondente
    ao resultado da verificação.
    
    Parâmetros:
        p (universal): argumento que será verificado.

    Devolve:
        bool: True caso p seja uma pedra, False caso contrário"""
    
    if p in (" ","O","X"):
        return True
    return False

def eh_pedra_branca(p):
    """
    Recebe um argumento p, e verifica se corresponde a um TAD pedra que represente uma pedra branca. Devolve um bool correspondente
    ao resultado da verificação.
    
    Parâmetros:
        p (universal): argumento que será verificado.

    Devolve:
        bool: True caso p seja uma pedra branca, False caso contrário"""
    if p==cria_pedra_branca():
        return True
    return False

def eh_pedra_preta(p):
    """
    Recebe um argumento p, e verifica se corresponde a um TAD pedra que represente uma pedra preta. Devolve um bool correspondente
    ao resultado da verificação.
    
    Parâmetros:
        p (universal): argumento que será verificado.

    Devolve:
        bool: True caso p seja uma pedra preta, False caso contrário"""
    if p==cria_pedra_preta():
        return True
    return False

def pedras_iguais(p1,p2):
    """
    Recebe dois argumentos, p1 e p2, e verifica se correspondem a TAD's pedra iguais. Devolve um bool correspondente
    ao resultado da verificação.
    
    Parâmetros:
        p1 (universal): argumento que será verificado.
        p2 (universal): argumento que será verificado.

    Devolve:
        bool: True caso p1 e p2 sejam pedras iguais, False caso contrário"""
    if eh_pedra(p1) and p1==p2:
        return True
    return False

def pedra_para_str(p):
    """
    Recebe um TAD pedra, e devolve a sua representação em string
    
    Parâmetros:
        p (TAD pedra): Pedra

    Devolve:
        str: representação em string da pedra p"""
    return p

def str_para_pedra(p):
    """
    Recebe uma string p, e devolve a pedra que p representa
    
    Parâmetros:
        p (str): Representação em string de uma pedra

    Devolve:
        TAD pedra: Pedra representada em string por p"""
    if p == "X":
        return cria_pedra_preta()
    if p == "O":
        return cria_pedra_branca()
    if p == " ":
        return cria_pedra_neutra()

#///////////////////////////////////ALTO NÍVEL///////////////////////////////////

def eh_pedra_jogador(p):
    """
    Recebe um TAD pedra, e verifica se pertence a um jogador. Devolve um bool correspondente ao resultado da verificação
    
    Parâmetros:
        p (TAD pedra): Pedra a ser verificada

    Devolve:
        bool: True se p for a pedra de um jogador, False caso contrário"""
    
    if eh_pedra_branca(p) or eh_pedra_preta(p):
        return True
    return False

def pedra_para_int(p):
    """
    Recebe um TAD pedra, e devolve a sua representação em inteiro
    
    Parâmetros:
        p (TAD pedra): Pedra

    Devolve:
        int: representação em inteiro da pedra p"""
    if eh_pedra_preta(p):
        return 1
    elif eh_pedra_branca(p):
        return -1
    else:
        return 0

def pedra_int_para_str(p_int):
    """
    Recebe um inteiro p_int que representa uma pedra, e devolve a representação dessa pedra em string
    
    Parâmetros:
        p_int (int): Representação em inteiro de uma pedra

    Devolve:
        str: representação em string da pedra representada por p_int"""
    if p_int == 1:
        return "X"
    elif p_int == -1:
        return "O"
    else:
        return " "

#//////////////////////////////////TABULEIRO//////////////////////////////////////

#//////////////////////////////////BAIXO NÍVEL//////////////////////////////////  

def cria_tabuleiro_vazio(n):
    """
    Recebe um inteiro correspodente ao número de órbitas do tabuleiro a ser criado, verifica a sua validade, e devolve um TAD tabuleiro.
    O TAD tabuleiro é representado por um dicionário, com uma chave "n" que contém o número de órbitas, e outras chaves que armazenam as pedras
    em cada posição do tabuleiro que contenha a pedra de um jogador. Se uma posição não contém a pedra de um jogador, não existirá um par
    chave-valor que lhe corresponda.
    
    Parâmetros:
        n (int): número de órbitas

    Devolve:
        dict: Dicionário que representa o TAD tabuleiro
        
    Exceções:
        ValueError: Levantada caso n não seja um inteiro entre 2 e 5 inclusive"""
    
    if not(2 <= n <= 5 and isinstance(n,int)):
        raise ValueError("cria_tabuleiro_vazio: argumento invalido")
    return {"n":n}

def cria_tabuleiro(n,tp,tb):
    """
    Recebe um inteiro correspodente ao número de órbitas do tabuleiro a ser criado e dois tuplos de posições, um para as pedras pretas e
    outro para as pedras brancas, verifica a sua validade, e devolve um TAD tabuleir com n órbitas e com posições preenchidas de acordo
    com os tuplos de posições
    
    Parâmetros:
        n (int): número de órbitas
        tp (tuple): tuplo que contém as posições associadas a pedras pretas
        tb (tuple): tuplo que contém as posições associadas a pedras brancas

    Devolve:
        dict: Dicionário que representa o TAD tabuleiro
        
    Exceções:
        ValueError: Levantada caso n não seja um inteiro entre 2 e 5 inclusive, caso tp e tb não sejam tuplos ou caso tenham posições repetidas
        dentro de si ou entre elas, e caso alguma das posições em tp e tb não corresponda a um TAD posição ou não seja uma posição válida no
        tabuleiro """
    
    if not(2 <= n <= 5 and isinstance(n,int) and isinstance(tp,tuple) and isinstance(tb,tuple) and\
        len(set(tb))==len(tb) and len(set(tp))==len(tp) and \
        all(eh_posicao_valida(pos,n) for pos in tp+tb) and not any(pos in tb for pos in tp)):
            raise ValueError("cria_tabuleiro: argumentos invalidos")

    tab=cria_tabuleiro_vazio(n)
    for pos in tp:
        tab[pos]=cria_pedra_preta()
    
    for pos in tb:
        tab[pos]=cria_pedra_branca()
    return tab

def obtem_numero_orbitas(tab):
    """
    Recebe um tabuleiro e devolve o seu número de órbitas.

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro

    Devolve:
        int: número de órbitas
    """
    return tab["n"]

def obtem_pedra(tab,pos):
    """
    Recebe um tabuleiro e uma posição e devolve a pedra dessa posição.

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        pos (TAD posição): posição

    Devolve:
        TAD pedra: pedra associada à posição pos no tabuleiro tab
    """
    if pos in tab:
        return tab[pos]
    return cria_pedra_neutra()

def obtem_linha_horizontal(tab,pos):
    """
    Recebe um tabuleiro e uma posição e devolve um tuplo contendo as posições que fazem parte da linha horizontal que contém pos,
    ordenada da esquerda para a direita.

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        pos (TAD posição): posição

    Devolve:
        tuple(pos,pos,pos...): linha horizontal
    """
    line_pos = obtem_pos_lin(pos)
    h_line=()
    for i in range(2*obtem_numero_orbitas(tab)):
        new_pos=cria_posicao(max_valid_columns[i],line_pos)
        h_line+=((new_pos,obtem_pedra(tab,new_pos)),)
    return h_line

def obtem_linha_vertical(tab,pos):
    """
    Recebe um tabuleiro e uma posição e devolve um tuplo contendo as posições que fazem parte da linha vertical que contém pos,
    ordenada de cima para baixo.

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        pos (TAD posição): posição

    Devolve:
        tuple(pos,pos,pos...): linha vertical
    """
    col_pos = obtem_pos_col(pos)
    v_line=()
    for i in range(2*obtem_numero_orbitas(tab)):
        new_pos=cria_posicao(col_pos,i+1)
        v_line+=((new_pos,obtem_pedra(tab,new_pos)),)
    return v_line

def obtem_primeiro_el_diagonais(tab,pos):
    """
    Recebe um tabuleiro e uma posição e devolve uma lista que contém os indices da coluna e da linha do primeiro elemento da diagonal e da anti
    diagonal que passam em pos.

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        pos (TAD posição): posição

    Devolve:
        list(int,int,int,int): lista de indíces
    """
    n = obtem_numero_orbitas(tab)
    col_pos = obtem_pos_col(pos)
    line_pos = obtem_pos_lin(pos)
    col_num = ord(col_pos)-ord("a")+1

    if col_num >= line_pos:
        col_idx_d = col_num-line_pos
        line_d=1
    else:
        col_idx_d=0
        line_d=line_pos-col_num+1

    if col_num + line_pos -1 <= n*2:
        col_idx_a = 0
        line_a = col_num+line_pos-1
    else:
        col_idx_a = line_pos + col_num - (2*n+1)
        line_a = n*2

    return [col_idx_d,line_d,col_idx_a,line_a]

def obtem_linhas_diagonais(tab,pos):
    """
    Recebe um tabuleiro e uma posição e devolve um tuplo de tuplos, em que o primeiro subtuplo contém as posições que fazem parte da diagonal 
    que contém pos, ordenadas da esquerda para a direita, e outro contém as posições da antidiagonal, ordenadas da esquerda para a direita

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        pos (TAD posição): posição

    Devolve:
        tuple(tuple(pos,pos,pos...),tuple(pos,pos,pos,...)): tuplo da diagonal e antidiagonal
    """
    n = obtem_numero_orbitas(tab)
    valid_columns=max_valid_columns[:2*n]
    valid_lines=max_valid_lines[:2*n]

    col_idx_d,line_d,col_idx_a,line_a=obtem_primeiro_el_diagonais(tab,pos)

    diag=()
    adiag=()
    d= True
    a = True
    for i in range(n*2):
        if d and col_idx_d+i < len(valid_columns) and line_d+i-1< len(valid_lines):
            new_pos = cria_posicao(valid_columns[col_idx_d+i],line_d+i)
            diag+=((new_pos,obtem_pedra(tab,new_pos)),)
        else:
            d = False

        if a and col_idx_a+i < len(valid_columns) and line_a-i>0:
            new_pos = cria_posicao(valid_columns[col_idx_a+i],line_a-i)
            adiag+=((new_pos,obtem_pedra(tab,new_pos)),)
        else:
            a = False
    return (diag,adiag)

def obtem_posicoes_neutras(tab):
    """
    Recebe um tabuleiro e devolve um tuplo contendo as posições que não têm pedras de nenhum jogador.

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro

    Devolve:
        tuplo(pos,pos,pos...): tuplo de posições sem pedra de nenhumm jogador
    """
    n = obtem_numero_orbitas(tab)
    valid_columns=max_valid_columns[:2*n]
    valid_lines=max_valid_lines[:2*n]

    pos_neutras=()

    for col in valid_columns:
        for line in valid_lines:
            pos = cria_posicao(col,line)
            if pos not in tab:
                pos_neutras+=(pos,)
    return pos_neutras

def obtem_posicoes_pedra(tab,p):
    """
    Recebe um tabuleiro e uma pedra e devolve um tuplo contendo as posições que têm pedras iguais a p

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        p (TAD pedra): pedra

    Devolve:
        tuplo(pos,pos,pos...): tuplo de posições com pedras iguais a p
    """
    n=obtem_numero_orbitas(tab)
    if eh_pedra_jogador(p):
        pos_pedra=[]
        for pos in tab:
            if obtem_pedra(tab,pos)==p:
                pos_pedra.append(pos)
        return ordena_posicoes(tuple(pos_pedra),n)
    
    return ordena_posicoes(obtem_posicoes_neutras(tab),n)

def coloca_pedra(tab,pos,p):
    """
    Recebe um tabuleiro e uma pedra e uma posição pos e devolve um tabuleiro em que a posição pos está ocupada pela pedra p

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        pos (TAD posição): posição
        p (TAD pedra): pedra

    Devolve:
        TAD tabuleiro: tabuleiro modificado
    """
    if eh_pedra_jogador(p):
        tab[pos]=p
    elif pos in tab:
        del tab[pos]
    return tab

def remove_pedra(tab,pos):
    """
    Recebe um tabuleiro e uma posição pos e devolve um tabuleiro em que a posição pos não está ocupada por nenhuma pedra

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        pos (TAD posição): posição

    Devolve:
        TAD tabuleiro: tabuleiro modificado
    """
    if eh_pedra_jogador(obtem_pedra(tab,pos)):
        del tab[pos]
    return tab

def eh_tabuleiro(tab):
    """
    Recebe um argumento tab, e verifica se corresponde a um TAD tabuleiro como definido anteriormente. Devolve um bool correspondente
    ao resultado da verificação.
    
    Parâmetros:
        tab (universal): argumento que será verificado.

    Devolve:
        bool: True caso tab seja um tabuleiro, False caso contrário"""
    
    if not isinstance(tab,dict) or len(tab)<1:
        return False
    key_iter=iter(tab)
    next(key_iter)

    if not ("n" in tab and 1<tab["n"]<6):
        return False

    if not all(eh_posicao_valida(pos,tab["n"]) and eh_pedra_jogador(tab[pos]) for pos in key_iter):
        return False
    return True

def tabuleiros_iguais(t1,t2):
    """
    Recebe dois argumentos tab1 e tab2, e verifica se correspondem a TAD's tabuleiro iguais. Devolve um bool correspondente
    ao resultado da verificação.
    
    Parâmetros:
        tab1 (universal): argumento que será verificado.
        tab2 (universal): argumento que será verificado.

    Devolve:
        bool: True caso tab1 e tab2 sejam tabuleiros iguais, False caso contrário"""
    if eh_tabuleiro(t1) and t1==t2:
        return True

def tabuleiro_para_str(tab):
    """
    Recebe um tabuleiro tab, e devolve a string correspondente à representação gráfica do tabuleiro
    
    Parâmetros:
        tab (TAD tabuleiro): tabuleiro

    Devolve:
        str: representação gráfica do tabuleiro"""
    
    n = obtem_numero_orbitas(tab)
    valid_columns = max_valid_columns[:2*n]
    valid_lines = max_valid_lines[:2*n]

    s = "    " + "   ".join(valid_columns) + "\n"

    for line in valid_lines:
        s += f"{'0' if line != 10 else ''}{line} "
        s += "-".join(f"[{pedra_para_str(obtem_pedra(tab, cria_posicao(col, line)))}]" for col in valid_columns)
        if line != valid_lines[-1]:
            s += "\n    " + "|   " * (len(valid_columns) - 1) + "|\n"

    return s

def cria_copia_tabuleiro(tab):
    """
    Recebe um tabuleiro tab, e devolve uma cópia do tabuleiro
    
    Parâmetros:
        tab (TAD tabuleiro): tabuleiro

    Devolve:
        TAD tabuleiro: cópia do tabuleiro"""
    n = obtem_numero_orbitas(tab)
    tab_copy = cria_tabuleiro_vazio(n)
    key_iter=iter(tab)
    for i in range(1):
        next(key_iter)
    for pos in key_iter:
        tab_copy=coloca_pedra(tab_copy,pos,obtem_pedra(tab,pos))
    return tab_copy

#///////////////////////////////////ALTO NÍVEL///////////////////////////////////

def obtem_orbitas(tab):
    """
    Recebe um tabuleiro e devolve as órbitas desse tabuleiro a partir da função cria_orbitas

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
    
    Devolve:
        list(list(pos,pos,pos,...),list(pos,pos,pos,...),...): Lista de listas, em que cada sublista representa uma órbita e contém
        as posições dessa órbita.
    """
    return cria_orbitas(obtem_numero_orbitas(tab))

def obtem_orbita(tab,orbita):
    """
    Recebe um tabuleiro e um indice de uma orbita e devolve essa órbita

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        orbita (int) :indice da orbita
    
    Devolve:
        list(pos,pos,pos,...):lista que representa uma órbita e contém as posições dessa órbita.
    """
    return obtem_orbitas(tab)[orbita]

def move_pedra(tab,p1,p2):
    """
    Recebe um tabuleiro e duas posições, p1 e p2, e move a pedra de p1 para p2

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        p1 (TAD posição): posição que vai ceder a pedra
        p2 (TAD posição): posição que vai receber a pedra

    Devolve:
        TAD tabuleiro: tabuleiro modificado
    """
    tab=coloca_pedra(tab,p2,obtem_pedra(tab,p1))
    tab=remove_pedra(tab,p1)
    return tab

def troca_pedra(tab,p1,p2):
    """
    Recebe um tabuleiro e duas posições, p1 e p2, e troca a pedra de p1 com a pedra de p2

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        p1 (TAD posição): posição 
        p2 (TAD posição): posição 

    Devolve:
        TAD tabuleiro: tabuleiro modificado
    """
    temp_pedra2=obtem_pedra(tab,p2)
    tab=move_pedra(tab,p1,p2)
    tab=coloca_pedra(tab,p1,temp_pedra2)
    return tab

def obtem_posicao_seguinte(tab, pos ,s):
    """
    Recebe um tabuleiro tab, uma posição pos e um bool,s e obtem a posição seguinte de pos quando o tabuleiro rodar no sentido horário, caso 
    s seja True, e no sentido anti-horário, caso s seja False

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        p1 (TAD posição): posição 
        s (bool): Indicador do sentido da rotação

    Devolve:
        TAD posição: posição seguinte de pos
    """
    orbit_pos=obtem_orbita_posicao(pos,obtem_numero_orbitas(tab))
    orbit = obtem_orbita(tab ,orbit_pos)
    next_pos_idx=(orbit.index(pos)+(s*2-1))%len(orbit)
    return orbit[next_pos_idx]

def roda_tabuleiro(tab):
    """
    Recebe um tabuleiro tab e roda o tabuleiro no sentido anti-horário

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro

    Devolve:
        TAD tabuleiro: tabuleiro após a rotação
    """
    for orbit in obtem_orbitas(tab):
        for pos in orbit[-2::-1]:
            tab=troca_pedra(tab,orbit[-1],pos)
    return tab
        
def verifica_linha_pedras(tab,pos,jog,k):
    """Recebe um tabuleiro, uma posição, uma pedra correspondente a um jogador e outro inteiro, k, correspondente a um número 
       de pedras consecutivas e verifica se existe uma sequência de pelo menos k pedras do jogador jog consecutivas que contenha
       uma pedra na posição pos. Devolve um bool correspondente ao resultado da verificação.

    Parâmetros:
        tab (TAD tabuleiro) - tabuleiro
        pos (TAD posição) - posição
        jog (TAD pedra) - pedra do jogador, pode ser 1 ou -1
        k (int) - número de peças consecutivas

    Devolve:
        bool - True se existir uma sequência de peças de acordo com as condições estabelecidas, False caso contrário
    """
    if obtem_pedra(tab,pos)==jog:
        func=[obtem_linha_horizontal(tab,pos),obtem_linha_vertical(tab,pos)]+list(obtem_linhas_diagonais(tab,pos))
        for line in func:
            pos_idx = line.index(((pos),obtem_pedra(tab,pos)))
            counter=k-1
            offset=1
            next_bool=True
            prev_bool=True
            while counter > 0 and (next_bool or prev_bool):
                if next_bool and pos_idx+offset < len(line) and line[pos_idx+offset][1]==jog:
                    counter-=1
                else:
                    next_bool=False
                    
                if prev_bool and pos_idx-offset >= 0 and line[pos_idx-offset][1]==jog:
                    counter-=1
                else:
                    prev_bool=False
                offset+=1
            if counter <=0:
                return True
    return False

#////////////////////////////////////JOGO//////////////////////////////////////

def eh_vencedor(tab,jog):
    """
    Recebe um tabuleiro tab e uma pedra jog e verifica se existe uma sequência de pedras igual a jog com 2*n pedras, com n = número de órbitas
    
    Parâmetros:
        tab (TAD tabuleiro): tabuleiro.
        jog (TAD pedra): pedra de um jogador

    Devolve:
        bool: True caso exista uma sequência de 2*n pedras, False caso contrário"""
    n = obtem_numero_orbitas(tab)
    for pos in obtem_posicoes_pedra(tab,jog):
        if verifica_linha_pedras(tab,pos,jog,2*n):
            return True
    return False

def obtem_vencedor(tab):
    """
    Recebe um tabuleiro tab aonde o jogo já terminou e indica se foi empate ou se um dos jogadores venceu
    
    Parâmetros:
        tab (TAD tabuleiro): tabuleiro.

    Devolve:
        TAD pedra: pedra do jogador vencedor ou pedra neutra se o jogo acabou em empate"""
    n = obtem_numero_orbitas(tab)
    winners=[]
    for jog in [cria_pedra_branca(),cria_pedra_preta()]:
        for pos in obtem_posicoes_pedra(tab,jog):
            if verifica_linha_pedras(tab,pos,jog,2*n):
                winners.append(jog)
                break
    if len(winners)==1:
        return winners[0]
    return cria_pedra_neutra()

def eh_fim_jogo(tab):
    """
    Recebe um tabuleiro tab e verifica se o jogo já acabou. Devolve um bool correspondetne ao resultado da verificação
    
    Parâmetros:
        tab (TAD tabuleiro): tabuleiro.

    Devolve:
        bool: True se o jogo acabou, False caso contrário"""
    if eh_vencedor(tab,cria_pedra_branca()) or eh_vencedor(tab,cria_pedra_preta()) or len(obtem_posicoes_neutras(tab))==0:
        return True
    return False

def escolhe_movimento_manual(tab):
    """Recebe um tabuleiro, pede input ao utilizador para fazer uma jogada numa posição livre, pedindo repetidamente caso o input
       não seja uma posição válida e livre, e devolve a posição escolhida

    Parâmetros:
        tab (TAD tabuleiro) - tabuleiro

    Devolve:
        TAD posição - posição escolhida
    """ 
    while True:
        pos = (input("Escolha uma posicao livre:"))
        if not(len(pos)>=2 and pos[0] in max_valid_columns and pos[1:].isdigit() and int(pos[1:]) in max_valid_lines):
            continue
        else:
            pos=str_para_posicao(pos)
            if eh_posicao_valida(pos,obtem_numero_orbitas(tab)) and obtem_pedra(tab,pos)==cria_pedra_neutra():
                break
    return pos

def facil(tab,jog):
    """
    Recebe um tabuleiro tab e uma pedra jog e devolve uma posição escolhida de acordo com a estratégia fácil do enunciado

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        jog (TAD pedra): pedra do jogador

    Devolve:
        TAD posição: posição escolhida
    """
    n=obtem_numero_orbitas(tab)
    tab_copia=cria_copia_tabuleiro(tab)
    tab_copia=roda_tabuleiro(tab_copia)
    pos_livres=ordena_posicoes(obtem_posicoes_neutras(tab),n)
    for pos in pos_livres:
        next_pos=obtem_posicao_seguinte(tab,pos,False)
        pos_adj_tup=obtem_posicoes_adjacentes(next_pos,n,True)
        for pos_adj in pos_adj_tup:
            if obtem_pedra(tab_copia,pos_adj)==jog:
                return pos
    return pos_livres[0]
        
def normal(tab,jog):
    """
    Recebe um tabuleiro tab e uma pedra jog e devolve uma posição escolhida de acordo com a estratégia normal do enunciado

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        jog (TAD pedra): pedra do jogador

    Devolve:
        TAD posição: posição escolhida
    """
    n=obtem_numero_orbitas(tab)
    if eh_pedra_preta(jog):
        adv=cria_pedra_branca()
    else:
        adv=cria_pedra_preta()

    pos_livres=ordena_posicoes(obtem_posicoes_neutras(tab),n)

    for L in range(2*n,0,-1):
            for pos_l in pos_livres:
                next_pos=obtem_posicao_seguinte(tab,pos_l,False)
                tab_copia=cria_copia_tabuleiro(tab)
                tab_copia=roda_tabuleiro(tab_copia)
                tab_copia=coloca_pedra(tab_copia,next_pos,jog)
                if verifica_linha_pedras(tab_copia,next_pos,jog,L):
                    return pos_l
                            
            for pos_l in pos_livres:
                next_pos=obtem_posicao_seguinte(tab,obtem_posicao_seguinte(tab,pos_l,False),False)
                tab_copia=cria_copia_tabuleiro(tab)
                tab_copia=roda_tabuleiro(tab_copia)
                tab_copia=roda_tabuleiro(tab_copia)
                tab_copia=coloca_pedra(tab_copia,next_pos,adv)
                if verifica_linha_pedras(tab_copia,next_pos,adv,L):
                    return pos_l

    return pos_livres[0]

def escolhe_movimento_auto(tab,jog,lvl):
    """
    Recebe um tabuleiro tab, uma pedra jog e um nível de dificuldade lvl e devolve uma posição escolhida de acordo com a estratégia lvl
    do enunciado

    Parâmetros:
        tab (TAD tabuleiro): tabuleiro
        jog (TAD pedra): pedra do jogador
        lvl (str): nível de dificuldade

    Devolve:
        TAD posição: posição escolhida
    """
    if lvl=="facil":
        return facil(tab,jog)
    else:
        return normal(tab,jog)

def orbito(n,modo,jog):
    """Recebe um inteiro n, correspondente ao número de órbitas do tabuleiro, um modo de jogo e uma string correspondente a uma pedra de um
       jogador, verifica a validade dos argumentos, e corre um jogo entre dois utilizadores caso o modo sejs  "2jogadores" e entre
       o utilizador, que joga com a pedra "jog", e o computador de dificuldade fácil ou normal, dependendo do modo.
    
    Parâmetros:
        n (int): número de órbitas do tabuleiro
        modo (str): modo de jogo
        jog (str): representação da pedra do jogador em string

    Devolve:
        int - representação em inteiro da pedra do jogador vencedor ou 0 no caso de empate
    
    Exceções:
        ValueError: Levantada caso n não seja um inteiro entre 2 e 5 inclusive, caso o modo não seja uma string igual a "facil", "normal"
        ou "2jogadores" e caso jog não seja a representação em string de uma pedra de um jogador"""
    if not(isinstance(n,int) and n in range(2,6) and modo in ('facil','normal','2jogadores') and eh_pedra_jogador(str_para_pedra(jog))):
        raise ValueError("orbito: argumentos invalidos")
    tab=cria_tabuleiro_vazio(n)
    turnos=[cria_pedra_preta(),cria_pedra_branca()]
    i=0
    print(f"Bem-vindo ao ORBITO-{n}.")
    if modo != "2jogadores":
        print(f"Jogo contra o computador ({modo}).")
        print(f"O jogador joga com '{jog}'.")

        print(tabuleiro_para_str(tab))

        jog=str_para_pedra(jog)
        adv= turnos[(turnos.index(jog)+1)%2]

        while not (eh_fim_jogo(tab)):
            if turnos[i] == jog:
                print("Turno do jogador.")
                tab=coloca_pedra(tab,escolhe_movimento_manual(tab),jog)
                i=(i+1)%2
                tab=roda_tabuleiro(tab)
                print(tabuleiro_para_str(tab))
            else:
                print(f'Turno do computador ({modo}):')
                tab=coloca_pedra(tab,escolhe_movimento_auto(tab,adv,modo),adv)
                i=(i+1)%2
                tab=roda_tabuleiro(tab)
                print(tabuleiro_para_str(tab))
        
        winner = obtem_vencedor(tab)
        if winner == jog:
            print("VITORIA")
        elif winner == adv:
            print("DERROTA")
        else:
            print("EMPATE")

        return pedra_para_int(winner)
        
    else:
        print("Jogo para dois jogadores.")
        print(tabuleiro_para_str(tab))
        while not (eh_fim_jogo(tab)):
            print(f"Turno do jogador '{pedra_para_str(turnos[i])}'.")
            tab=coloca_pedra(tab,escolhe_movimento_manual(tab),turnos[i])
            i=(i+1)%2
            tab=roda_tabuleiro(tab)
            print(tabuleiro_para_str(tab))
                
        winner = obtem_vencedor(tab)
        if winner != cria_pedra_neutra():
            print(f"VITORIA DO JOGADOR '{pedra_para_str(winner)}'")
        else:
            print("EMPATE")

        return pedra_para_int(winner)
