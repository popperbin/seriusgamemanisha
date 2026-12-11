extends RefCounted

## Catálogo narrativo del capítulo 1 (NAR-01/NAR-02, `data/narrativa/mensajes.json`).
## Solo se usan las transmisiones marcadas `mvp`; el material del capítulo 2
## (NAR-03/NAR-04) queda fuera de esta versión.

const RUTA := "res://data/narrativa/mensajes.json"
const APARATO := "res://assets/narrativa/codec/aparato-1.png"
const RETRATOS := {
	"ingeniero": "res://assets/narrativa/personajes/frente-64.png",
	"retransmision_sia": "res://assets/narrativa/instituciones/sia-enlace.png",
	"sia": "res://assets/narrativa/instituciones/sia-enlace.png",
	"modulo_local": "res://assets/narrativa/instituciones/sia-enlace.png",
	"archivo": "res://assets/narrativa/documentos/expediente.png",
}
## Transmisiones que entrega cada instalación (código del búnker de Nicolain).
const POR_INSTALACION := {
	"ALM-01": ["D01", "R01"],
	"LAB-02": ["D02", "R02"],
	"CON-03": ["D03", "R03"],
}
const INICIO := "R00"
const EPILOGO := "E01"

static var _datos: Dictionary = {}
static var _mensajes: Dictionary = {}


static func datos() -> Dictionary:
	if _datos.is_empty():
		_datos = JSON.parse_string(FileAccess.get_file_as_string(RUTA))
		for mensaje: Dictionary in _datos.mensajes:
			_mensajes[mensaje.id] = mensaje
	return _datos


static func transmision(id: String) -> Dictionary:
	datos()
	return _mensajes.get(id, {})


static func emisor(quien: String) -> Dictionary:
	return datos().emisores.get(quien, {"nombre_visible": quien, "frecuencia": null})


static func frecuencia(quien: String) -> String:
	var valor = emisor(quien).get("frecuencia")
	return valor if valor is String else ""


static func retrato(quien: String) -> Texture2D:
	return load(RETRATOS[quien]) if RETRATOS.has(quien) else null


static func aparato() -> Texture2D:
	return load(APARATO)


static func es_documento(id: String) -> bool:
	return str(transmision(id).get("tipo", "")) == "documento"
