
CATALOGO = {
    "Ingeniería en Computación": [
        {"nombre": "Matematica Genneral", "creditos":2,
         "sesiones": [(1, 7, 9), (3, 7, 9)]},
         {"nombre": "Ingles Basico", "creditos": 2,
          "sesiones": [(3, 7, 9), (5, 7, 9)]},
        {"nombre": "Matematica Discreta", "creditos": 4,
         "sesiones": [(1, 15, 17), (3, 15, 17)]},
        {"nombre": "Introducción a la Programación", "creditos": 3,
         "sesiones": [(2, 7, 9), (4, 7, 9)]},
         {"nombre": "Taller de Programación", "creditos": 3,
          "sesiones": [(2, 9, 11), (4, 9, 11)]},
        {"nombre": "Fundamentos de Organización de Computadoras", "creditos": 4,
         "sesiones": [(1, 13, 15), (3, 13, 15)]},
         {"nombre": "Comunicación Escrita", "creditos": 2,
          "sesiones": [(2, 15, 17), (4, 15, 17)]},
          {"nombre": "Comunicaión Oral", "creditos": 1,
           "sesiones": [(4, 15, 18)]},

    
    
    
    
    
    
    
    
    
    
    
    
    
    ],
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    "Ingeniería en Producción": [
        {"nombre": "Química General", "creditos": 3,
         "sesiones": [(1, 7, 9), (4, 7, 8)]},
    ],
    "Administración de Empresas": [
        {"nombre": "Contabilidad Financiera", "creditos": 3,
         "sesiones": [(0, 9, 11), (2, 9, 10)]},
    ],
}
HORAS_SIN_ESTUDIO = {7, 8, 9}

HORAS_POR_CREDITO = 2


def horas_estudio(curso):
    return curso["creditos"] * HORAS_POR_CREDITO


def horas_ocupadas(cursos):
    """Conjunto de (día, hora) que ya ocupan las clases."""
    return {(d, h) for c in cursos for d, ini, fin in c["sesiones"]
            for h in range(ini, fin)}


def detectar_choques(cursos):
    """Devuelve pares de cursos que se traslapan."""
    choques = []
    for i, a in enumerate(cursos):
        for b in cursos[i + 1:]:
            if horas_ocupadas([a]) & horas_ocupadas([b]):
                choques.append((a["nombre"], b["nombre"]))
    return choques


def acomodar_estudio(cursos, hora_inicio=7, hora_fin=21, dias=range(6)):
    """
    Reparte las horas de estudio de cada curso en los huecos libres,
    rotando de día para no amontonar todo en uno.
    Devuelve (bloques, sin_lugar):
      bloques  = [(nombre, día, hora), ...]
      sin_lugar = {nombre: horas que no cupieron}
    """
    ocupado = horas_ocupadas(cursos)
    dias = list(dias)
    bloques, sin_lugar = [], {}

    for n, curso in enumerate(cursos):
        pendientes = horas_estudio(curso)
        i = n                 # cada curso arranca en un día distinto
        fallos = 0
        while pendientes > 0 and fallos < len(dias):
            dia = dias[i % len(dias)]
            i += 1
            libre = next((h for h in range(hora_inicio, hora_fin)
                          if (dia, h) not in ocupado and h not in HORAS_SIN_ESTUDIO), None)
                          
            if libre is None:
                fallos += 1
                continue
            fallos = 0
            ocupado.add((dia, libre))
            bloques.append((curso["nombre"], dia, libre))
            pendientes -= 1
        if pendientes:
            sin_lugar[curso["nombre"]] = pendientes

    return bloques, sin_lugar












































































































