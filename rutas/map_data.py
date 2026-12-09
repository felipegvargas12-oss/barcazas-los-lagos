import unicodedata

MAP_POINTS = {
    'Rampa Pargua (Calbuco)': {
        'name': 'Rampa Pargua (Calbuco)',
        'latitude': -41.7927842,
        'longitude': -73.4589761,
        'note': 'Ubicación aproximada de la rampa.',
        'approximate_reference': False,
    },
    'Rampa Chacao (Ancud)': {
        'name': 'Rampa Chacao (Ancud)',
        'latitude': -41.8307425,
        'longitude': -73.511737,
        'note': 'Ubicación aproximada de la rampa.',
        'approximate_reference': False,
    },
    'Terminal Embarcadero Hornopirén (Hualaihué)': {
        'name': 'Terminal Embarcadero Hornopirén (Hualaihué)',
        'latitude': -41.9660516,
        'longitude': -72.4706795,
        'note': 'Punto referencial del centro de Hornopirén, no una ubicación verificada del embarcadero.',
        'approximate_reference': True,
    },
    'Puerto Montt': {
        'name': 'Terminal / Rampa Puerto Montt',
        'latitude': -41.4718,
        'longitude': -72.9396,
        'note': 'Punto referencial en Puerto Montt.',
        'approximate_reference': True,
    },
    'Isla Tenglo': {
        'name': 'Embarcadero Isla Tenglo',
        'latitude': -41.4845,
        'longitude': -72.9522,
        'note': 'Punto referencial en Isla Tenglo.',
        'approximate_reference': True,
    },
    'Calbuco': {
        'name': 'Terminal / Rampa Calbuco',
        'latitude': -41.7725,
        'longitude': -73.1306,
        'note': 'Punto referencial en Calbuco.',
        'approximate_reference': True,
    },
    'Isla Puluqui': {
        'name': 'Rampa Isla Puluqui (Chope / Machil)',
        'latitude': -41.7875,
        'longitude': -73.0819,
        'note': 'Punto referencial en Isla Puluqui.',
        'approximate_reference': True,
    },
    'Quellón': {
        'name': 'Rampa Quellón',
        'latitude': -43.1186,
        'longitude': -73.6167,
        'note': 'Punto referencial en Quellón.',
        'approximate_reference': True,
    },
    'Chaitén': {
        'name': 'Rampa Chaitén',
        'latitude': -42.9189,
        'longitude': -72.7103,
        'note': 'Punto referencial en Chaitén.',
        'approximate_reference': True,
    },
    'Hornopirén': {
        'name': 'Rampa Hornopirén',
        'latitude': -41.9660516,
        'longitude': -72.4706795,
        'note': 'Punto referencial en Hornopirén.',
        'approximate_reference': True,
    },
    'Caleta Gonzalo': {
        'name': 'Rampa Caleta Gonzalo',
        'latitude': -42.5597,
        'longitude': -72.6003,
        'note': 'Punto referencial en Caleta Gonzalo.',
        'approximate_reference': True,
    },
    'Caleta La Arena': {
        'name': 'Rampa Caleta La Arena',
        'latitude': -41.6939,
        'longitude': -72.6361,
        'note': 'Punto referencial en Caleta La Arena.',
        'approximate_reference': True,
    },
    'Caleta Puelche': {
        'name': 'Rampa Caleta Puelche',
        'latitude': -41.7417,
        'longitude': -72.6819,
        'note': 'Punto referencial en Caleta Puelche.',
        'approximate_reference': True,
    },
}


def _normalizar(texto):
    sin_tildes = ''.join(
        c for c in unicodedata.normalize('NFD', texto.strip().lower())
        if unicodedata.category(c) != 'Mn'
    )
    return sin_tildes


def buscar_punto_mapa(nombre_terminal):
    if not nombre_terminal:
        return None
    texto = nombre_terminal.strip()
    if texto in MAP_POINTS:
        return MAP_POINTS[texto]

    buscado = _normalizar(texto)
    for clave, punto in MAP_POINTS.items():
        clave_norm = _normalizar(clave)
        if buscado == clave_norm or buscado in clave_norm or clave_norm in buscado:
            return punto
    return None