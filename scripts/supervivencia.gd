extends RefCounted

signal cambiado

const Mochila := preload("res://scripts/mochila.gd")
const MAXIMO := 100.0
const COSTE_HAMBRE := 45.0
const NIVEL_AL_LLEGAR_AL_LABORATORIO := 55.0
const NIVEL_AL_LLEGAR_A_CONTENCION := MAXIMO * 0.1
const NIVEL_EN_REINTENTO := MAXIMO * 0.5

var salud := MAXIMO
var hambre := MAXIMO
var sed := MAXIMO
var resistencia := MAXIMO
var almacen_completado := false
var laboratorio_completado := false
var llego_a_contencion := false
var _reintento_contencion := false
var _longitud_tramo := 0.0
var _sed_inicio_tramo := MAXIMO
var _resistencia_inicio_tramo := MAXIMO
var _nivel_destino := MAXIMO


func salir_del_almacen() -> void:
	if almacen_completado:
		return
	almacen_completado = true
	_registrar_hambre()


func salir_del_laboratorio() -> void:
	if laboratorio_completado:
		return
	laboratorio_completado = true
	_registrar_hambre()


func iniciar_tramo_exterior(distancia: float, nivel_destino: float) -> void:
	_longitud_tramo = maxf(distancia, 1.0)
	_sed_inicio_tramo = sed
	_resistencia_inicio_tramo = resistencia
	_nivel_destino = nivel_destino


func recorrer_exterior(distancia_restante: float) -> void:
	if llego_a_contencion or _longitud_tramo <= 0.0:
		return

	var progreso := 1.0 - clampf(distancia_restante / _longitud_tramo, 0.0, 1.0)
	var sed_previa := roundi(sed)
	var resistencia_previa := roundi(resistencia)
	sed = minf(sed, lerpf(_sed_inicio_tramo, _nivel_destino, progreso))
	resistencia = minf(resistencia, lerpf(_resistencia_inicio_tramo, _nivel_destino, progreso))
	if roundi(sed) != sed_previa or roundi(resistencia) != resistencia_previa:
		cambiado.emit()


func llegar_a_contencion() -> void:
	if llego_a_contencion:
		return
	llego_a_contencion = true
	cambiado.emit()


func preparar_contencion() -> String:
	if not llego_a_contencion or _reintento_contencion:
		return ""
	if sed < MAXIMO and resistencia < MAXIMO:
		return "Bebe agua y usa la inyección antes de entrar."
	if sed < MAXIMO:
		return "Bebe agua antes de entrar."
	if resistencia < MAXIMO:
		return "Usa la inyección antes de entrar."
	return ""


func actualizar_salud(valor: float) -> void:
	salud = clampf(valor, 0.0, MAXIMO)
	cambiado.emit()


func registrar_derrota_contencion() -> bool:
	if _reintento_contencion:
		actualizar_salud(0.0)
		return false

	_reintento_contencion = true
	salud = 1.0
	sed = NIVEL_EN_REINTENTO
	resistencia = NIVEL_EN_REINTENTO
	cambiado.emit()
	return true


func motivo_para_reservar(id: StringName) -> String:
	match id:
		&"barras", &"racion":
			return "Saciedad al máximo." if hambre >= MAXIMO else ""
		&"agua", &"inyeccion":
			return "Guárdalo para la entrada a Contención." if not llego_a_contencion else ""
		&"botiquin":
			return "Salud al máximo." if salud >= MAXIMO else ""
	return ""


func usar(mochila: Mochila, id: StringName) -> void:
	if not mochila.tiene_objeto(id) or not motivo_para_reservar(id).is_empty():
		return
	match id:
		&"barras", &"racion":
			hambre = minf(hambre + COSTE_HAMBRE, MAXIMO)
		&"agua":
			sed = MAXIMO
		&"inyeccion":
			resistencia = MAXIMO
		&"botiquin":
			salud = MAXIMO
		_:
			return
	mochila.consumir_objeto(id)
	cambiado.emit()


func _registrar_hambre() -> void:
	hambre = maxf(0.0, hambre - COSTE_HAMBRE)
	cambiado.emit()
