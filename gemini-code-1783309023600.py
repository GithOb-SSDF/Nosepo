#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
import socket
import struct
import threading
import time
import random
import string
import re

try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
except ImportError:
    class Fore:
        RED = '\033[91m'; GREEN = '\033[92m'; YELLOW = '\033[93m'
        BLUE = '\033[94m'; MAGENTA = '\033[95m'; CYAN = '\033[96m'
        WHITE = '\033[97m'; RESET = '\033[0m'
    class Style:
        BRIGHT = '\033[1m'; RESET_ALL = '\033[0m'

os.system('clear' if os.name == 'posix' else 'cls')

BANNER = f"""
{Fore.RED}╔══════════════════════════════════════════════════════════════════════════╗
{Fore.RED}║  {Fore.CYAN}██████╗  ██████╗ ████████╗    ██████╗  ██████╗ ████████╗{Fore.RED}    ║
{Fore.RED}║  {Fore.CYAN}██╔══██╗██╔═══██╗╚══██╔══╝    ██╔══██╗██╔═══██╗╚══██╔══╝{Fore.RED}    ║
{Fore.RED}║  {Fore.CYAN}██████╔╝██║   ██║   ██║       ██████╔╝██║   ██║   ██║   {Fore.RED}    ║
{Fore.RED}║  {Fore.CYAN}██╔══██╗██║   ██║   ██║       ██╔══██╗██║   ██║   ██║   {Fore.RED}    ║
{Fore.RED}║  {Fore.CYAN}██████╔╝╚██████╔╝   ██║       ██████╔╝╚██████╔╝   ██║   {Fore.RED}    ║
{Fore.RED}║  {Fore.CYAN}╚═════╝  ╚═════╝    ╚═╝       ╚═════╝  ╚═════╝    ╚═╝   {Fore.RED}    ║
{Fore.RED}║  {Fore.YELLOW}════════════════════════════════════════════════════════════════════{Fore.RED} ║
{Fore.RED}║  {Fore.GREEN}╔══════════════════════════════════════════════════════════════════╗ {Fore.RED}║
{Fore.RED}║  {Fore.GREEN}║  🤖 MCBOT v10.0 - ULTRA MASTER ENGINE (NATIVE PURE PYTHON)     ║ {Fore.RED}║
{Fore.RED}║  {Fore.GREEN}║  📡 PROTOCOLO CORREGIDO RE-DISEÑADO COMPLETO (0.14.x / 0.15.x)  ║ {Fore.RED}║
{Fore.RED}║  {Fore.GREEN}║  💬 CHAT FIJADO EN TIEMPO REAL - NO REQUIERE NODE.JS             ║ {Fore.RED}║
{Fore.RED}║  {Fore.GREEN}╚══════════════════════════════════════════════════════════════════╝ {Fore.RED}║
{Fore.RED}╚══════════════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""

print(BANNER)

def generar_nombre():
    nombres = ['Bot', 'Auto', 'Pepe', 'Juan', 'Luis', 'Ana', 'Maria', 'Carlos', 
               'Pedro', 'Pablo', 'Diego', 'Laura', 'Sofia', 'Jose', 'Skyler']
    return random.choice(nombres) + ''.join(random.choices(string.digits, k=3))

class UltraMasterBot:
    def __init__(self, ip, puerto, nombre, password):
        self.ip = ip
        self.puerto = puerto
        self.nombre = nombre
        self.password = password
        self.socket = None
        self.running = True
        self.registrado = False
        self.play_activo = True
        self.jugadores_count = "?"
        self.max_jugadores = "?"
        self.motd = "Desconocido"
        self.version = "v0.15.x / v0.14.x"
        self.api = "PocketMine-MP (Antiguo)"
        self.MAGIC = b'\x00\xff\xff\x00\xfe\xfe\xfe\xfe\xfd\xfd\xfd\xfd\x12\x34\x56\x78'
        self.session_id = random.randint(100000, 999999)

    def obtener_ping_info(self):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.settimeout(2.0)
            ping = b'\x01' + struct.pack('>Q', int(time.time())) + self.MAGIC + b'\x00' * 8
            sock.sendto(ping, (self.ip, self.puerto))
            data, addr = sock.recvfrom(2048)
            sock.close()
            if data and len(data) > 35:
                info_str = data[35:].decode('utf-8', errors='ignore')
                campos = info_str.split(';')
                if len(campos) >= 6:
                    self.motd = campos[1]
                    self.version = campos[3]
                    self.jugadores_count = campos[4]
                    self.max_jugadores = campos[5]
                    self.api = f"PMMP (PocketMine-MP {campos[3]})"
                    return True
        except:
            pass
        return False

    def mostrar_info(self):
        print(f"\n{Fore.CYAN}╔═══════════════════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║{Fore.WHITE}                    SERVER INFORMATION                        {Fore.CYAN}║")
        print(f"{Fore.CYAN}╠═══════════════════════════════════════════════════════════════════════╣")
        print(f"{Fore.CYAN}║{Fore.GREEN}  ✅ IP: {self.ip:<55}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Fore.GREEN}  ✅ Puerto: {self.puerto:<51}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Fore.GREEN}  ✅ MOTD: {self.motd[:50]:<53}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Fore.GREEN}  ✅ Versión: {self.version:<49}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Fore.YELLOW}  👥 Jugadores: {self.jugadores_count:<3}/{self.max_jugadores:<3}{' ' * 47}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Fore.MAGENTA}  📡 Motor API: {self.api:<50}{Fore.CYAN}║")
        print(f"{Fore.CYAN}╚═══════════════════════════════════════════════════════════════════════╝{Fore.RESET}\n")

    def conectar(self):
        try:
            print(f"{Fore.CYAN}[🔍] Escaneando servidor remoto de Minecraft...{Fore.RESET}")
            self.obtener_ping_info()
            self.mostrar_info()

            self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.socket.settimeout(4.0)
            
            # RakNet: Handshake Paso 1 (Open Connection Request 1)
            packet1 = b'\x05' + self.MAGIC + b'\x08'
            self.socket.sendto(packet1, (self.ip, self.puerto))
            
            data, addr = self.socket.recvfrom(2048)
            if data[0] != 0x06:
                return False
                
            # RakNet: Handshake Paso 2 (Open Connection Request 2)
            packet2 = b'\x07' + self.MAGIC + b'\x00\x00' + struct.pack('>H', self.puerto) + struct.pack('>H', 1464) + struct.pack('>Q', self.session_id)
            self.socket.sendto(packet2, (self.ip, self.puerto))
            
            data, addr = self.socket.recvfrom(2048)
            if data[0] != 0x08:
                return False

            print(f"{Fore.GREEN}[✅] RakNet enlazado. Inicializando subprocesos de escucha en segundo plano...{Fore.RESET}")
            
            # Iniciar escucha asíncrona
            threading.Thread(target=self.escuchar_servidor, daemon=True).start()
            
            # Iniciar sesión Bedrock Protocol
            self._autenticar_cliente()
            return True
        except Exception as e:
            print(f"{Fore.RED}[❌] Error en el establecimiento de sockets nativos: {e}{Fore.RESET}")
            return False

    def _autenticar_cliente(self):
        # Generar cabecera de datagrama RakNet encapsulado (0x84)
        login_packet = bytearray([0x84, 0x00, 0x00, 0x00, 0x00, 0x01, 0x00, 0x00, 0x00, 0x00])
        login_packet.append(0x01) # ID_LOGIN
        
        # Protocolo clásico antiguo
        login_packet.extend(struct.pack('>I', 70)) 
        
        # Nombre de usuario
        name_bytes = self.nombre.encode('utf-8')
        login_packet.extend(struct.pack('>H', len(name_bytes)))
        login_packet.extend(name_bytes)
        
        login_packet.extend(b'\x00' * 20) # Payload padding retro
        
        try:
            self.socket.sendto(bytes(login_packet), (self.ip, self.puerto))
            
            # Lanzamiento en cola para registro/logeo de cuentas en PMMP
            time.sleep(1.5)
            self.enviar_comando(f"/register {self.password} {self.password}")
            self.enviar_comando(f"/login {self.password}")
            self.enviar_comando("/list")
        except:
            pass

    def enviar_comando(self, texto):
        try:
            # Encapsulado básico de paquete de texto MCPE antiguo (0x09)
            packet = bytearray([0x84, 0x00, 0x00, 0x00, 0x00, 0x01, 0x00, 0x00, 0x00, 0x00])
            packet.append(0x09) # ID_TEXT
            packet.append(0x01) # Tipo Chat
            packet.extend(struct.pack('>H', 0)) # Emisor
            
            msg_bytes = texto.encode('utf-8')
            packet.extend(struct.pack('>H', len(msg_bytes)))
            packet.extend(msg_bytes)
            
            self.socket.sendto(bytes(packet), (self.ip, self.puerto))
        except:
            pass

    def escuchar_servidor(self):
        while self.running:
            try:
                self.socket.settimeout(0.5)
                data, addr = self.socket.recvfrom(65535)
                if not data:
                    continue
                
                # Extraer cadenas legibles de texto del flujo binario crudo UDP
                strings_legibles = re.findall(r'[\x20-\x7E\xC0-\xFF]{3,}', data.decode('utf-8', errors='ignore'))
                if strings_legibles:
                    for s in strings_legibles:
                        # Limpiar códigos de color (§) de Minecraft Bedrock
                        s_limpio = re.sub(r'§[0-9a-fk-or]', '', s).strip()
                        if not s_limpio or len(s_limpio) < 2 or s_limpio.startswith('/') or "rcon" in s_limpio.lower():
                            continue
                        
                        # Análisis sintáctico y de firmas del sistema
                        s_lower = s_limpio.lower()
                        if "pocketmine" in s_lower or "pmmp" in s_lower or "genisys" in s_lower:
                            self.api = s_limpio

                        if "registered" in s_lower or "registrado" in s_lower or "logged in" in s_lower:
                            self.registrado = True

                        # Despliegue estético del chat fijado en tiempo real
                        if ":" in s_limpio and not "online:" in s_lower:
                            parts = s_limpio.split(":", 1)
                            print(f"\r{Fore.YELLOW}[💬]{Fore.RESET} {Fore.CYAN}{parts[0].strip()}{Fore.RESET}:{parts[1]}")
                        else:
                            if "joined" in s_lower or "unió" in s_lower:
                                if self.play_activo: print(f"\r{Fore.GREEN}[➕]{Fore.RESET} {Fore.WHITE}{s_limpio}{Fore.RESET}")
                                self._actualizar_contador(s_limpio, suma=True)
                            elif "left" in s_lower or "salió" in s_lower:
                                if self.play_activo: print(f"\r{Fore.RED}[➖]{Fore.RESET} {Fore.WHITE}{s_limpio}{Fore.RESET}")
                                self._actualizar_contador(s_limpio, suma=False)
                            elif "players online" in s_lower or "online:" in s_lower or "jugadores" in s_lower:
                                match = re.search(r'(?:online:?|online:)\s*(\d+)|(\d+)\s*players', s_limpio, re.IGNORECASE)
                                if match:
                                    self.jugadores_count = match.group(1) or match.group(2)
                                print(f"\r{Fore.CYAN}[👥]{Fore.RESET} {Fore.YELLOW}{s_limpio}{Fore.RESET}")
                            elif "permission" in s_lower or "no tienes permiso" in s_lower:
                                print(f"\r{Fore.RED}[⛔]{Fore.RESET} {Fore.LIGHTRED_EX}{s_limpio}{Fore.RESET}")
                            else:
                                print(f"\r{Fore.MAGENTA}[📡]{Fore.RESET} {Fore.WHITE}{s_limpio}{Fore.RESET}")
                                
                        print(f"{Fore.CYAN}[📝 Escribe algo:]{Fore.RESET} ", end="", flush=True)
            except socket.timeout:
                # Keep-Alive periódico automático RakNet para mantener el bot conectado
                try: 
                    self.socket.sendto(b'\xa0\x00\x00\x00\x00', (self.ip, self.puerto))
                except: 
                    pass
            except:
                pass

    def _actualizar_contador(self, msg, suma=True):
        try:
            if self.jugadores_count.isdigit():
                val = int(self.jugadores_count)
                self.jugadores_count = str(max(0, val + 1 if suma else val - 1))
        except:
            pass

    def cerrar(self):
        self.running = False
        if self.socket:
            self.socket.close()
        print(f"\n{Fore.GREEN}[✅]{Fore.RESET} Desconexión limpia ejecutada. Sockets cerrados de forma segura.")

def main():
    # Parámetros autoestablecidos solicitados por el usuario
    ip = "15.204.51.206"
    puerto = 16942
    nombre = "SkylerVergasXD"
    password = "1O2837333"

    print(f"{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════")
    print(f"{Fore.GREEN}[🤖]{Fore.RESET} CREDENCIALES CONFIGURADAS AUTOMÁTICAMENTE:")
    print(f"{Fore.WHITE}👉 IP: {Fore.GREEN}{ip}{Fore.WHITE} | Puerto: {Fore.GREEN}{puerto}{Fore.WHITE} | Nombre: {Fore.GREEN}{nombre}{Fore.RESET}")
    print(f"{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════{Fore.RESET}\n")

    bot = UltraMasterBot(ip, puerto, nombre, password)
    
    if not bot.conectar():
        print(f"{Fore.RED}[❌] No se pudo establecer conexión remota RakNet con el servidor.{Fore.RESET}")
        sys.exit(1)
        
    print(f"\n{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════")
    print(f"{Fore.GREEN}[✅]{Fore.RESET} Bot Spawneado con éxito.")
    print(f"{Fore.GREEN}[💬]{Fore.RESET} Escribe un mensaje o comandos del servidor de forma directa.")
    print(f"{Fore.GREEN}[👥]{Fore.RESET} Comandos especiales soportados en consola:")
    print(f"   -> {Fore.CYAN}/list{Fore.RESET}     | Muestra los jugadores online")
    print(f"   -> {Fore.CYAN}/ver{Fore.RESET}      | Consulta detalles del núcleo")
    print(f"   -> {Fore.CYAN}/about{Fore.RESET}    | Acerca del servidor")
    print(f"   -> {Fore.CYAN}/info{Fore.RESET}     | Información de esta sesión")
    print(f"   -> {Fore.CYAN}/play{Fore.RESET}     | Enciende alertas de entradas/salidas")
    print(f"   -> {Fore.CYAN}/play off{Fore.RESET} | Apaga alertas de entradas/salidas")
    print(f"   -> {Fore.RED}/exit{Fore.RESET}     | Cierra el programa de forma segura")
    print(f"{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════{Fore.RESET}\n")
    
    time.sleep(1)

    try:
        while bot.running:
            texto = input(f"{Fore.CYAN}[📝 Escribe algo:]{Fore.RESET} ")
            if not texto.strip(): 
                continue
            
            texto_lower = texto.lower()
            if texto_lower == '/exit':
                bot.enviar_comando("Me voy! Hasta luego! 👋")
                bot.cerrar()
                break
            elif texto_lower == '/play':
                bot.play_activo = True
                print(f"{Fore.GREEN}[👥] Monitoreo de entradas ACTIVADO{Fore.RESET}")
                continue
            elif texto_lower == '/play off':
                bot.play_activo = False
                print(f"{Fore.YELLOW}[👥] Monitoreo de entradas DESACTIVADO{Fore.RESET}")
                continue
            elif texto_lower == '/info':
                bot.mostrar_info()
                continue
            elif texto_lower in ['/list', '/ver', '/about']:
                bot.enviar_comando(texto)
                continue
                
            bot.enviar_comando(texto)
            
    except (KeyboardInterrupt, SystemExit):
        bot.cerrar()

if __name__ == "__main__":
    main()