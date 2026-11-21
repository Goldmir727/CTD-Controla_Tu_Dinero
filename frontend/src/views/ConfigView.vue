<template>
  <main class="page">
    <div class="eyebrow">AJUSTES</div>

    <div class="eyebrow">MI CUENTA</div>
    <button class="item" @click="toggle('perfil')">
      <span style="display: flex; gap: 10px; align-items: center">
        <img v-if="me.foto_url" :src="me.foto_url" alt="Tu foto" class="avatar" />
        <i v-else class="bi bi-person-circle" style="font-size: 34px"></i>
        <span>{{ me.nombre }}<br /><small>{{ correoMask }}</small></span>
      </span><span>›</span>
    </button>
    <div v-if="open === 'perfil'" class="panel">
      <div style="text-align: center">
        <img v-if="me.foto_url" :src="me.foto_url" alt="Tu foto" class="avatar-lg" />
        <div>
          <button class="link" @click="fotoInput?.click()">Cambiar foto</button>
          <span v-if="me.foto_url"> · </span>
          <button v-if="me.foto_url" class="link" @click="quitarFoto">Quitar</button>
        </div>
        <input ref="fotoInput" type="file" accept="image/*" hidden @change="elegirFoto" />
        <p v-if="err.foto" class="alert" role="alert" aria-live="assertive">{{ err.foto }}</p>
      </div>
      <input v-model="nombreEdit" placeholder="Nombre" aria-label="Nombre" class="input" />
      <button class="btn-mint" :disabled="busy.perfil" @click="guardarPerfil">
        <span v-if="busy.perfil" class="spinner"></span>Guardar nombre
      </button>
      <p v-if="msg.perfil" class="ok" role="status" aria-live="polite">{{ msg.perfil }}</p>
      <hr class="divider" />
      <div class="eyebrow">CAMBIAR CORREO</div>
      <input v-model="correoNuevo" type="email" placeholder="Nuevo correo" aria-label="Nuevo correo" class="input" />
      <input v-model="correoPass" type="password" placeholder="Confirma tu contraseña" aria-label="Confirma tu contraseña" class="input" />
      <button class="btn-mint" :disabled="busy.correo" @click="cambiarCorreo">
        <span v-if="busy.correo" class="spinner"></span>Cambiar correo
      </button>
      <p v-if="msg.correo" class="ok" role="status" aria-live="polite">{{ msg.correo }}</p>
      <p v-if="err.correo" class="alert" role="alert" aria-live="assertive">{{ err.correo }}</p>
      <hr class="divider" />
      <div class="eyebrow">CAMBIAR CONTRASEÑA</div>
      <p class="sub">Te enviamos un código de 10 dígitos a {{ me.correo }}.</p>
      <button class="btn-ghost" :disabled="busy.pw" @click="enviarCodigoPw">
        <span v-if="busy.pw" class="spinner"></span>Enviar código
      </button>
      <input v-model="pw.code" inputmode="numeric" autocomplete="one-time-code" maxlength="10"
        placeholder="Código de 10 dígitos" aria-label="Código de 10 dígitos" class="input" style="letter-spacing: 0.25em; text-align: center" />
      <input v-model="pw.nueva" type="password" minlength="8" placeholder="Nueva contraseña (8+)" aria-label="Nueva contraseña" class="input" />
      <input v-model="pw.conf" type="password" placeholder="Repite la nueva contraseña" aria-label="Repite la nueva contraseña" class="input" />
      <button class="btn-mint" :disabled="busy.pw" @click="confirmarPassword">
        <span v-if="busy.pw" class="spinner"></span>Guardar contraseña
      </button>
      <p v-if="msg.pw" class="ok" role="status" aria-live="polite">{{ msg.pw }}</p>
      <p v-if="err.pw" class="alert" role="alert" aria-live="assertive">{{ err.pw }}</p>
    </div>

    <div class="eyebrow">PREFERENCIAS</div>
    <button class="item" @click="toggle('apariencia')"><span>Apariencia</span><span>{{ tema === 'dark' ? 'Oscuro' : 'Claro' }} ›</span></button>
    <div v-if="open === 'apariencia'" class="panel row2">
      <button :class="['chip', tema === 'light' ? 'on' : '']" @click="setTema('light')">Claro</button>
      <button :class="['chip', tema === 'dark' ? 'on' : '']" @click="setTema('dark')">Oscuro</button>
    </div>
    <button class="item" @click="toggle('moneda')"><span>País y moneda<small>{{ paisNombre }} · {{ me.moneda }}</small></span><span>›</span></button>
    <div v-if="open === 'moneda'" class="panel row2">
<p class="sub" style="margin: 0; flex-basis: 100%">
        El país define el formato de los números. Tus cifras nunca cambian: solo
        cómo se escriben.
      </p>
      <button
        v-for="p in catalogoPaises"
        :key="p.codigo"
        :class="['chip', paisEdit === p.codigo ? 'on' : '']"
        @click="elegirPais(p.codigo)"
      >{{ p.nombre }} {{ p.simbolo }}</button>
      <p v-if="avisoMoneda" class="alert" style="flex-basis: 100%">{{ avisoMoneda }}</p>
      <button class="btn-mint" :disabled="busy.moneda || !paisEdit" @click="guardarMoneda">
        <span v-if="busy.moneda" class="spinner"></span>Guardar
      </button>
    </div>
    <button class="item" @click="toggle('idioma')"><span>Idioma de captura por voz<small>{{ idiomas.find((x) => x.codigo === idiomaEdit)?.nombre || idiomaEdit }}</small></span><span>›</span></button>
    <div v-if="open === 'idioma'" class="panel row2">
      <p class="sub" style="margin: 0; flex-basis: 100%">
        Idioma en el que se transcribe tu voz. Se deduce del pais al crear la cuenta.
      </p>
      <button
        v-for="i in idiomas"
        :key="i.codigo"
        :class="['chip', idiomaEdit === i.codigo ? 'on' : '']"
        @click="idiomaEdit = i.codigo"
      >{{ i.nombre }}</button>
      <button class="btn-mint" :disabled="busy.moneda" @click="guardarIdioma">
        <span v-if="busy.moneda" class="spinner"></span>Guardar
      </button>
      <p v-if="msg.moneda" class="sub" role="status" aria-live="polite">{{ msg.moneda }}</p>
    </div>
    <button class="item" @click="toggle('periodo')">
      <span>Cómo cuentas el mes<small>{{ me.usa_quincena ? 'Por quincenas (cada 15 días)' : 'Por mes completo' }}</small></span>
      <span>›</span>
    </button>
    <div v-if="open === 'periodo'" class="panel row2">
      <p class="sub" style="margin: 0; flex-basis: 100%">
        Define en qué corte ves "cómo vas". No cambia tus movimientos ni tu dinero:
        solo cómo se agrupan los días para proyectar. Si te pagan cada 15 días,
        elige quincena.
      </p>
      <button :class="['chip', !me.usa_quincena ? 'on' : '']" @click="setPeriodo(false)">Por mes</button>
      <button :class="['chip', me.usa_quincena ? 'on' : '']" @click="setPeriodo(true)">Por quincena</button>
      <p v-if="msg.periodo" class="sub" role="status" aria-live="polite" style="flex-basis: 100%">{{ msg.periodo }}</p>
      <p v-if="err.periodo" class="alert" role="alert" aria-live="assertive" style="flex-basis: 100%">{{ err.periodo }}</p>
    </div>
    <button class="item" @click="toggle('semana')"><span>Inicio de semana</span><span>{{ semana }} ›</span></button>
    <div v-if="open === 'semana'" class="panel row2">
      <button :class="['chip', semana === 'Lunes' ? 'on' : '']" @click="setSemana('Lunes')">Lunes</button>
      <button :class="['chip', semana === 'Domingo' ? 'on' : '']" @click="setSemana('Domingo')">Domingo</button>
    </div>

    <div class="eyebrow">FINANZAS</div>
    <button class="item" @click="toggle('cuentas')"><span>Cuentas ({{ cuentas.length }})</span><span>›</span></button>
    <div v-if="open === 'cuentas'" class="panel">
      <div v-for="c in cuentas" :key="c.id" class="line">
        <span>{{ c.nombre }} <small>· {{ c.tipo }} · ${{ fmt(c.saldo_actual) }}</small></span>
        <button class="btn-ghost" :disabled="busy.cuentas" @click="borrarCuenta(c.id)">Borrar</button>
      </div>
      <input v-model="nc.nombre" placeholder="Nueva cuenta (Ej. Banco)" aria-label="Nombre de la nueva cuenta" class="input" />
      <div class="row2">
        <select v-model="nc.tipo" class="input" aria-label="Tipo de cuenta">
          <option value="efectivo">Efectivo</option><option value="banco">Banco</option>
          <option value="bolsa">Bolsa</option><option value="otro">Otro</option>
        </select>
        <NumeroInput v-model="nc.saldo" placeholder="$ inicial" aria-label="Saldo inicial" />
      </div>
      <button class="btn-mint" :disabled="busy.cuentas" @click="crearCuenta">
        <span v-if="busy.cuentas" class="spinner"></span>Crear cuenta
      </button>
      <p class="sub">¿Viene del “todo junto” y quieres separar? Crea la cuenta aquí restando del origen, sin hacer cuentas:</p>
      <div class="row2">
        <select v-model="div.origen" class="input" aria-label="Cuenta de origen">
          <option value="" disabled>Restar de…</option>
          <option v-for="c in cuentas" :key="c.id" :value="c.id">{{ c.nombre }} (${{ fmt(c.saldo_actual) }})</option>
        </select>
        <NumeroInput v-model="div.monto" placeholder="$ a mover" aria-label="Monto a mover" />
      </div>
      <input v-model="div.nombre" placeholder="Nombre nueva cuenta" aria-label="Nombre de la nueva cuenta" class="input" />
      <button class="btn-ghost" :disabled="busy.cuentas" @click="dividirCuenta">
        <span v-if="busy.cuentas" class="spinner"></span>Crear restando del origen
      </button>
      <p v-if="msg.cuentas" class="ok" role="status" aria-live="polite">{{ msg.cuentas }}</p>
      <p v-if="err.cuentas" class="alert" role="alert" aria-live="assertive">{{ err.cuentas }}</p>
    </div>

    <button class="item" @click="toggle('cats')"><span>Categorías ({{ cats.length }})</span><span>›</span></button>
    <div v-if="open === 'cats'" class="panel">
      <div v-for="c in cats" :key="c.id" class="line">
        <span>{{ c.nombre }} <small>· {{ c.tipo }}{{ c.activa ? '' : ' · inactiva' }}</small></span>
        <span>
          <button class="btn-ghost" @click="toggleCat(c)">{{ c.activa ? 'Desactivar' : 'Activar' }}</button>
        </span>
      </div>
      <div class="row2">
        <input v-model="ncat.nombre" placeholder="Nueva categoría" aria-label="Nombre de la nueva categoría" class="input" />
        <select v-model="ncat.tipo" class="input" aria-label="Tipo de categoría"><option value="gasto">Gasto</option><option value="ingreso">Ingreso</option><option value="ambos">Ambos</option></select>
      </div>
      <button class="btn-mint" :disabled="busy.cats" @click="crearCat">
        <span v-if="busy.cats" class="spinner"></span>Crear categoría
      </button>
      <p v-if="err.cats" class="alert" role="alert" aria-live="assertive">{{ err.cats }}</p>
    </div>

    <button class="item" @click="toggle('metodos')"><span>Métodos de pago ({{ metodos.length }})</span><span>›</span></button>
    <div v-if="open === 'metodos'" class="panel">
      <div v-for="m in metodos" :key="m.id" class="line">
        <span>{{ m.nombre }}</span>
        <button class="btn-ghost" @click="borrarMetodo(m.id)">Borrar</button>
      </div>
      <div class="row2">
        <input v-model="nmet" placeholder="Nuevo método" aria-label="Nombre del nuevo método de pago" class="input" />
        <button class="btn-mint" :disabled="busy.metodos" @click="crearMetodo">
          <span v-if="busy.metodos" class="spinner"></span>Crear
        </button>
      </div>
      <p v-if="err.metodos" class="alert" role="alert" aria-live="assertive">{{ err.metodos }}</p>
    </div>

    <div class="eyebrow">DATOS Y SEGURIDAD</div>
    <button class="item" @click="toggle('respaldo')"><span>Respaldo y exportación</span><span>›</span></button>    <div v-if="open === 'respaldo'" class="panel">
      <p class="sub" style="margin-bottom: 10px">
        Tus datos son tuyos: el Excel y el JSON salen sin plan. El informe en PDF es
        el único de PRO, porque viene armado para enseñárselo a alguien.
      </p>
      <div class="row2">
        <button class="btn-mint" :disabled="busy.excel" @click="descargarExcel">
          <span v-if="busy.excel" class="spinner"></span>Exportar Excel
        </button>
        <button class="btn-ghost" :disabled="busy.pdf || !esPro" @click="descargarPdf">
          <span v-if="busy.pdf" class="spinner"></span>Informe del mes (PDF)
        </button>
      </div>
<p v-if="!esPro" class="sub candado">
        <i class="bi bi-lock-fill"></i> El informe en PDF es de PRO. Para respaldar o
        revisar tus datos, el Excel de arriba y el JSON de abajo salen gratis.
        <button class="link pro-enlace" @click="$router.push('/pro')">Ver el plan PRO</button>
      </p>

      <hr class="divider" />
      <div class="row2">
        <button class="btn-mint" :disabled="busy.respaldo" @click="exportar">
          <span v-if="busy.respaldo" class="spinner"></span>Exportar JSON
        </button>
        <select v-model="impModo" class="input" aria-label="Modo de importación"><option value="agregar">Agregar</option><option value="reemplazar">Reemplazar</option></select>
      </div>
      <input type="file" accept=".json" aria-label="Importar respaldo JSON" @change="importar" :disabled="busy.respaldo" />
      <input type="file" accept=".xlsx" aria-label="Importar respaldo Excel" @change="importarExcel" :disabled="busy.respaldo" />
      <p v-if="msg.respaldo" class="ok" role="status" aria-live="polite">{{ msg.respaldo }}</p>
      <p v-if="err.respaldo" class="alert" role="alert" aria-live="assertive">{{ err.respaldo }}</p>
      <p v-if="msg.excel" class="ok" role="status" aria-live="polite">{{ msg.excel }}</p>
      <p v-if="err.excel" class="alert" role="alert" aria-live="assertive">{{ err.excel }}</p>
    </div>

    <div class="item" style="cursor: default">
      <span>2FA por correo<br /><small>{{ twofa ? 'Activado' : 'Protege tu cuenta con un código' }}</small></span>
      <button v-if="!twofa" class="btn-mint" :disabled="busy.twofa" @click="activar2fa">
        <span v-if="busy.twofa" class="spinner"></span>Activar
      </button>
      <button v-else class="btn-ghost" :disabled="busy.twofa" @click="desactivar2fa">
        <span v-if="busy.twofa" class="spinner"></span>Desactivar
      </button>
    </div>
    <p v-if="err.twofa" class="alert" role="alert" aria-live="assertive">{{ err.twofa }}</p>

    <button class="item" @click="toggle('whatsapp')">
      <span>Registrar por WhatsApp<small v-if="waVinculado">Conectado al {{ waTelefono }}</small><small v-else>Escribe o dicta tus gastos desde WhatsApp</small></span>
      <span>›</span>
    </button>
    <div v-if="open === 'whatsapp'" class="panel">
      <p v-if="waEstado.configurado" class="sub" style="margin: 0">
        Escríbele al bot lo que gastaste y te lo registra. También entiendes notas
        de voz, ingresos y pagos que se repiten.
      </p>
      <p v-else class="alert" style="margin: 0">
        El bot todavía no está habilitado. Se activa cuando el servidor tenga las
        credenciales de Meta.
      </p>

      <template v-if="waVinculado">
        <p class="sub" style="margin: 8px 0 0">
          <i class="bi bi-check-circle-fill"></i> Conectado. Ya puedes escribirle.
        </p>
        <button class="btn-ghost" @click="desvincular">Desconectar</button>
      </template>

      <template v-else-if="waEstado.configurado">
        <div class="field" style="margin-top: 10px">
          <label for="wa-tel">Tu número de WhatsApp</label>
          <input id="wa-tel" v-model="waTel" class="input" placeholder="3001234567" inputmode="numeric" />
        </div>
        <button class="btn-mint" :disabled="waEnviado" @click="pedirCodigo">
          <span v-if="waEnviado" class="spinner"></span>
          {{ waEnviado ? 'Código enviado…' : 'Enviarme un código' }}
        </button>
        <p v-if="msg.wa" class="sub" role="status" aria-live="polite">{{ msg.wa }}</p>
        <template v-if="waEnviado">
          <div class="field" style="margin-top: 10px">
            <label for="wa-cod">Código de 6 dígitos</label>
            <input id="wa-cod" v-model="waCodigo" class="input" placeholder="000000" inputmode="numeric" maxlength="6" />
          </div>
          <button class="btn-mint" :disabled="waCodigo.length < 4" @click="confirmarCodigo">Conectar</button>
        </template>
      </template>

      <p v-if="err.wa" class="alert" role="alert" aria-live="assertive">{{ err.wa }}</p>
    </div>

    <div class="eyebrow">DISPOSITIVOS CON SESIÓN ACTIVA</div>
    <button class="item" @click="toggle('dispositivos')"><span>Ver y administrar dispositivos<small>{{ sesiones.length }} sesión{{ sesiones.length !== 1 ? 'es' : '' }} activa{{ sesiones.length !== 1 ? 's' : '' }}</small></span><span>›</span></button>
    <div v-if="open === 'dispositivos'" class="panel">
      <p class="sub" style="margin: 0; flex-basis: 100%">
        Cada dispositivo donde iniciaste sesión aparece aquí. Toca "Cerrar" en
        cualquiera que no reconozcas: su sesión se desactiva inmediatamente y
        deberá iniciar sesión de nuevo.
      </p>
      <div v-if="sesiones.length === 0" class="sub" style="flex-basis: 100%; text-align: center; padding: 20px 0">
        No hay sesiones registradas todavía.
      </div>
      <div v-for="s in sesiones" :key="s.id" class="line">
        <div style="min-width: 0">
          <span>{{ s.device_name || 'Dispositivo sin nombre' }}</span>
          <div class="sub">
            {{ s.ip_address ? 'IP: ' + s.ip_address + '  ·  ' : '' }}
            {{ s.user_agent ? 'Navegador: ' + s.user_agent.slice(0, 60) : '' }}
          </div>
          <div class="sub" style="margin-top: 2px">
            {{ s.es_actual ? '● Este dispositivo' : '○ Otro dispositivo' }} ·
            Última actividad: {{ s.last_active_at ? new Date(s.last_active_at).toLocaleString() : '—' }} ·
            Creada: {{ s.created_at ? new Date(s.created_at).toLocaleDateString() : '—' }}
          </div>
        </div>
        <span>
          <span v-if="s.is_active" class="sub" style="color: var(--mint-text)">Activa</span>
          <span v-else class="sub" style="color: var(--danger-text)">Revocada</span>
          <span v-if="s.is_active && !s.es_actual" style="margin-left: 8px">
            <button class="btn-ghost" :disabled="busy.sesiones" @click="revocarSesion(s.id)">
              {{ busy.sesiones ? '…' : 'Cerrar' }}
            </button>
          </span>
        </span>
      </div>
      <p v-if="err.sesiones" class="alert" role="alert" aria-live="assertive">{{ err.sesiones }}</p>
    </div>

    <div class="eyebrow">ZONA DE PELIGRO</div>
    <div class="item" style="cursor: default">
      <span>Empezar desde cero<br /><small>Borra movimientos, presupuestos, metas y cuentas. Tu sesión se conserva.</small></span>
      <button v-if="!armado" class="btn-logout" style="width: auto; margin: 0" @click="armado = true">Reiniciar</button>
      <span v-else style="display: flex; gap: 8px">
        <button class="btn-logout" style="width: auto; margin: 0" :disabled="busy.reset" @click="reiniciar">
          <span v-if="busy.reset" class="spinner"></span>¿Seguro? Toca de nuevo
        </button>
        <button class="btn-ghost" @click="armado = false">No</button>
      </span>
    </div>
    <p v-if="err.reset" class="alert" role="alert" aria-live="assertive">{{ err.reset }}</p>

    <div class="eyebrow">APP</div>
    <div class="item" style="cursor: default">
      <span>Versión {{ version }}<br /><small>{{ msgUpdate }}</small></span>
      <button class="btn-ghost" :disabled="busy.update" @click="buscarUpdate">
        <span v-if="busy.update" class="spinner"></span>Buscar actualizaciones
      </button>
    </div>
    <div class="item" style="cursor: default; align-items: flex-start">
      <span>Instalar en el teléfono<br /><small>{{ instalarHint }}</small></span>
      <button v-if="!appInstalada" class="btn-mint" @click="instalarAhora">Instalar</button>
      <span v-else class="done-flag">INSTALADA ✓</span>
    </div>
    <p v-if="instalarMsg" class="sub">{{ instalarMsg }}</p>
    <button class="item" @click="toggle('pwa')"><span>Estado de instalación</span><span>›</span></button>

<div class="item tour-item">
      <span class="tour-text">Recorrido guiado<small>Repasa en 40 segundos todo lo que puedes hacer aquí</small></span>
      <button class="mini" :class="tourPendiente ? 'btn-new' : 'btn-ghost'" @click="abrirTour">{{ tourPendiente ? 'Ver' : 'Repetir' }}</button>
    </div>
    <div v-if="open === 'pwa'" class="panel">
      <div v-for="c in diag" :key="c.label" class="line">
        <span>{{ c.ok === null ? '○' : c.ok ? '✓' : '✗' }} {{ c.label }}<br /><small>{{ c.detalle }}</small></span>
      </div>
      <button class="btn-ghost" :disabled="busy.pwa" @click="revisarPwa">
        <span v-if="busy.pwa" class="spinner"></span>Revisar ahora
      </button>
    </div>

    <div class="eyebrow">LEGAL</div>
    <button class="item" @click="$router.push('/terminos')"><span>Términos y Condiciones</span><span>›</span></button>
    <button class="item" @click="$router.push('/datos')"><span>Política de Datos</span><span>›</span></button>
    <button class="item" @click="$router.push('/cookies')"><span>Política de Cookies</span><span>›</span></button>

<button class="btn-danger" :disabled="busy.logout" @click="logout">
        <span v-if="busy.logout" class="spinner"></span>Cerrar sesión
      </button>
  </main>
</template>

<script setup lang="ts">
import { computed, onMounted, reactive, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import NumeroInput from '../components/NumeroInput.vue'
import api from '../services/api'
import { configurarFormato } from '../utils/formato'
import { numero } from '../utils/formato'
import { useAuth } from '../stores/auth'
import { useTema } from '../composables/useTema'
import { usePwaInstall } from '../composables/usePwaInstall'
import { usePwaUpdate } from '../composables/usePwaUpdate'
import { archivoADataURL } from '../composables/useFoto'
import { confirmar } from '../composables/useConfirm'
import { useToast } from '../composables/useToast'
const router = useRouter()
const auth = useAuth()
const toast = useToast()
const me = ref({ nombre: '', correo: '', moneda: 'COP', pais: 'CO', pais_nombre: 'Colombia', idioma: 'es', foto_url: null as string | null, usa_quincena: false })
const fotoInput = ref<HTMLInputElement | null>(null)
const cuentas = ref<{ id: string; nombre: string; tipo: string; saldo_actual: number }[]>([])
const cats = ref<{ id: string; nombre: string; tipo: string; activa: boolean }[]>([])
const metodos = ref<{ id: string; nombre: string }[]>([])
const twofa = ref(false)
const sesiones = ref<{ id: string; device_id: string; device_name: string | null; ip_address: string | null; user_agent: string | null; is_active: boolean; last_active_at: string | null; created_at: string | null; expires_at: string | null; es_actual: boolean }[]>([])
const armado = ref(false)
const open = ref('')
const version = __APP_VERSION__
const msgUpdate = ref('Al día')
const { hayUpdate, buscando, buscar } = usePwaUpdate()
const { disponible: puedeInstalar, yaInstalada: appInstalada, esIOS, instalar: instalarApp, rescatar: rescatarInstall, diagnosticar } = usePwaInstall()
const diag = ref<{ ok: boolean | null; label: string; detalle: string }[]>([])
const instalarMsg = ref('')
const instalarHint = computed(() =>
  appInstalada.value ? 'Ya la tienes instalada.'
  : puedeInstalar.value ? 'Un toque y queda en tu pantalla principal.'
  : esIOS ? 'En Safari: Compartir → Añadir a pantalla de inicio.'
  : 'Si no sale el aviso, abre el menú ⋮ del navegador → Instalar app.'
)
async function instalarAhora() {
  instalarMsg.value = ''
  const ok = await instalarApp()
  if (!ok && !esIOS) instalarMsg.value = 'El navegador aún no lo ofrece: abre su menú ⋮ → “Instalar app” o “Añadir a pantalla principal”.'
}
async function revisarPwa() {
  busy.pwa = true
  try { diag.value = await diagnosticar() }
  finally { busy.pwa = false }
}
const { tema, aplicar: setTema } = useTema()
const semana = ref(localStorage.getItem('ctd-semana') || 'Lunes')
const nombreEdit = ref('')
const paisEdit = ref('CO')
const idiomaEdit = ref('es')
const idiomas = [
  { codigo: 'es', nombre: 'Español' },
  { codigo: 'en', nombre: 'English' },
  { codigo: 'pt', nombre: 'Português' },
]
const avisoMoneda = ref('')
const catalogoPaises = ref<{ codigo: string; nombre: string; moneda: string; simbolo: string }[]>([])
const paisNombre = computed(() => me.value.pais_nombre || me.value.pais || 'Colombia')
function elegirPais(cod: string) {
  paisEdit.value = cod
  avisoMoneda.value = ''
  // El formato se cambia de una, para que el usuario vea el efecto antes de
  // guardar y no se entere al salir de Ajustes.
  const p = catalogoPaises.value.find((x) => x.codigo === cod)
  if (p) configurarFormato(p.codigo, p.moneda)
}
const correoNuevo = ref('')
const correoPass = ref('')
const pw = reactive({ code: '', nueva: '', conf: '' })
const nc = reactive({ nombre: '', tipo: 'banco', saldo: null as number | null })
const div = reactive({ origen: '', nombre: '', monto: null as number | null })
const ncat = reactive({ nombre: '', tipo: 'gasto' })
const nmet = ref('')
const impModo = ref('agregar')
const busy = reactive({ perfil: false, moneda: false, periodo: false, wa: false, correo: false, pw: false, cuentas: false, cats: false, metodos: false, respaldo: false, excel: false, pdf: false, twofa: false, logout: false, update: false, reset: false, pwa: false, sesiones: false })
const msg = reactive({ perfil: '', correo: '', pw: '', cuentas: '', respaldo: '', excel: '', moneda: '', periodo: '', wa: '', sesiones: '' })
const err = reactive({ foto: '', correo: '', pw: '', cuentas: '', cats: '', metodos: '', respaldo: '', excel: '', moneda: '', periodo: '', wa: '', twofa: '', reset: '', sesiones: '' })
// El boton se deshabilita si no eres PRO, pero el usuario tiene que poder LEER
// por que esta bloqueado: un boton muerto sin explicacion parece un error.
const esPro = ref(false)

// El recorrido vive en App.vue (lo tiene que montar ahi para estar por encima de
// todo). Se le avisa por evento, igual que el cierre de sesion.
const tourPendiente = ref(false)
function abrirTour() { window.dispatchEvent(new CustomEvent('ctd:ver-tour')) }
onMounted(() => {
  try { tourPendiente.value = !JSON.parse(localStorage.getItem('ctd-tour-v4') || '{}').visto }
  catch { tourPendiente.value = false }
  void cargarWa()
})
const fmt = (n: number) => numero(n)
const correoMask = computed(() => {
  const [u = '', d = ''] = me.value.correo.split('@')
  if (!d) return me.value.correo
  return `${u.slice(0, 3)}********@${d}`
})

function toggle(k: string) { open.value = open.value === k ? '' : k }
function setSemana(s: string) { semana.value = s; localStorage.setItem('ctd-semana', s) }

async function recargar() {
  const [m, c, ca, me2, e] = await Promise.all([
    api.get('/auth/me'), api.get('/cuentas'),
    api.get('/categorias', { params: { solo_activas: false } }),
    api.get('/metodos-pago'), api.get('/auth/2fa/estado').catch(() => ({ data: { is_2fa_enabled: false } }))
  ])
  me.value = m.data; cuentas.value = c.data; cats.value = ca.data; metodos.value = me2.data
  twofa.value = e.data.is_2fa_enabled
  // Se lee capacidades y no solo plan: el backend es quien decide, no el boton.
  esPro.value = m.data.plan === 'pro' || !!m.data.capacidades?.export_excel
  paisEdit.value = m.data.pais || 'CO'
  idiomaEdit.value = m.data.idioma || 'es'
  configurarFormato(m.data.pais, m.data.moneda)
  nombreEdit.value = me.value.nombre
}

async function guardarPerfil() {
  busy.perfil = true; msg.perfil = ''
  try { await api.patch('/auth/me', { nombre: nombreEdit.value }); me.value.nombre = nombreEdit.value; msg.perfil = 'Nombre actualizado.' }
  finally { busy.perfil = false }
}
async function elegirFoto(ev: Event) {
  const file = (ev.target as HTMLInputElement).files?.[0]
  if (!file) return
  busy.perfil = true; err.foto = ''
  try {
    const url = await archivoADataURL(file)
    if (url.length > 300_000) { err.foto = 'Foto muy pesada.'; return }
    await api.patch('/auth/me', { foto_url: url })
    me.value.foto_url = url
    msg.perfil = 'Foto actualizada.'
  } catch { err.foto = 'No se pudo subir la foto.'; }
  finally { busy.perfil = false; if (fotoInput.value) fotoInput.value.value = '' }
}
async function quitarFoto() {
  busy.perfil = true
  try { await api.patch('/auth/me', { foto_url: null }); me.value.foto_url = null }
  finally { busy.perfil = false }
}
async function guardarMoneda() {
  busy.moneda = true
  try {
const { data } = await api.patch('/auth/me', { pais: paisEdit.value })
    me.value = data
    paisEdit.value = data.pais
    // El backend avisa cuando el pais y la moneda no coinciden. Sus cifras
    // siguen siendo las mismas: la app cambia el formato, nunca el valor.
    avisoMoneda.value = data.aviso_moneda || ''
    msg.moneda = data.aviso_moneda ? '' : 'Listo.'
    configurarFormato(data.pais, data.moneda)
  }
  finally { busy.moneda = false }
}
async function guardarIdioma() {
  busy.moneda = true
  try {
    const { data } = await api.patch('/auth/me', { idioma: idiomaEdit.value })
    me.value.idioma = data.idioma || idiomaEdit.value
    msg.moneda = 'Idioma actualizado.'
  } catch (e) {
    err.moneda = detalleError(e)
  } finally {
    busy.moneda = false
  }
}

/** El backend manda el motivo en `detail`; si no viene, algo mas grave Fallo. */
function detalleError(e: unknown): string {
  const r = (e as { response?: { data?: { detail?: string } } }).response
  return r?.data?.detail ?? 'Algo salió mal. Reintenta.'
}

/**
 * Vinculacion de WhatsApp. Dos pasos a proposito: primero se pide el codigo (que
 * viaja por el mismo WhatsApp, para comprobar que el numero es de quien dice
 * ser) y despues se pega. Pedir solo el numero no probaria nada.
 */
const waEstado = ref({ configurado: false, telefono: null as string | null, vinculado: false })
const waTel = ref('')
const waCodigo = ref('')
const waEnviado = ref(false)
const waVinculado = computed(() => waEstado.value.vinculado)
const waTelefono = computed(() => waEstado.value.telefono || '')

async function cargarWa() {
  try {
    const { data } = await api.get('/whatsapp/estado')
    waEstado.value = data
    if (data.telefono && !waVinculado.value) waTel.value = data.telefono
  } catch { /* si falla, la seccion queda en "no configurado" */ }
}
async function pedirCodigo() {
  busy.wa = true; err.wa = ''; msg.wa = ''
  try {
    const { data } = await api.post('/whatsapp/vincular', { telefono: waTel.value })
    waEnviado.value = true
    msg.wa = data.mensaje || 'Te mandé el código.'
  } catch (e: unknown) {
    err.wa = detalleError(e)
  } finally { busy.wa = false }
}
async function confirmarCodigo() {
  busy.wa = true; err.wa = ''; msg.wa = ''
  try {
    await api.post('/whatsapp/confirmar-vinculo', { codigo: waCodigo.value })
    waEnviado.value = false
    waCodigo.value = ''
    msg.wa = '¡Listo! Ya puedes escribirle al bot.'
    await cargarWa()
  } catch (e: unknown) {
    err.wa = detalleError(e)
  } finally { busy.wa = false }
}
async function desvincular() {
  busy.wa = true; err.wa = ''
  try { await api.delete('/whatsapp/vinculo'); await cargarWa() }
  catch (e: unknown) { err.wa = detalleError(e) }
  finally { busy.wa = false }
}

/**
 * El periodo de la revision (mes o quincena) es preferencia del usuario, no del
 * pais: la app razona por mes para cualquiera y solo quien cobre cada 15 dias
 * activa la quincena. Se cambia el corte REAL de los calculos, no el texto.
 */
async function setPeriodo(valor: boolean) {
  if (valor === me.value.usa_quincena) return
  busy.periodo = true; msg.periodo = ''; err.periodo = ''
  try {
    const { data } = await api.patch('/auth/me', { usa_quincena: valor })
    me.value.usa_quincena = data.usa_quincena
    msg.periodo = data.usa_quincena
      ? 'Ahora cuentas por quincenas: Inicio se mueve a la quincena del 1 al 15 y del 16 al final.'
      : 'Ahora cuentas por mes: Inicio se mueve del 1 al último día del mes.'
    // App.vue tiene el contexto del pais (lo usa el tour) y no se entera solo.
    window.dispatchEvent(new CustomEvent('ctd:periodo', { detail: data.usa_quincena }))
  } catch {
    err.periodo = 'No se pudo cambiar. Reintenta.'
  } finally { busy.periodo = false }
}
async function cambiarCorreo() {
  busy.correo = true; err.correo = ''; msg.correo = ''
  try {
    const { data } = await api.post('/auth/correo/cambiar', { nuevo_correo: correoNuevo.value.trim().toLowerCase(), password: correoPass.value })
    me.value.correo = data.correo; correoNuevo.value = ''; correoPass.value = ''
    msg.correo = 'Correo actualizado.'
  } catch (e: unknown) {
    const r = (e as { response?: { status?: number; data?: { detail?: string } } }).response
    err.correo = r?.status === 401 ? 'Contraseña incorrecta.' : (r?.data?.detail ?? 'No se pudo cambiar.')
  } finally { busy.correo = false }
}
async function enviarCodigoPw() {
  busy.pw = true; err.pw = ''; msg.pw = ''
  try { await api.post('/auth/password/solicitar', { correo: me.value.correo }); msg.pw = 'Código de 10 dígitos enviado. Revisa tu correo.' }
  catch (e: unknown) {
    const d = (e as { response?: { data?: { detail?: string } } }).response?.data?.detail
    err.pw = d ?? 'No se pudo enviar.'
  } finally { busy.pw = false }
}
async function confirmarPassword() {
  err.pw = ''; msg.pw = ''
  if (pw.nueva !== pw.conf) { err.pw = 'Las contraseñas no coinciden.'; return }
  busy.pw = true
  try {
    await api.post('/auth/password/confirmar', { correo: me.value.correo, code: pw.code, nueva_password: pw.nueva })
    pw.code = ''; pw.nueva = ''; pw.conf = ''
    msg.pw = 'Contraseña actualizada.'
  } catch { err.pw = 'Código inválido o vencido (10 min, 5 intentos).' }
  finally { busy.pw = false }
}
async function crearCuenta() {
  busy.cuentas = true; err.cuentas = ''; msg.cuentas = ''
  try { await api.post('/cuentas', { nombre: nc.nombre, tipo: nc.tipo, saldo_inicial: nc.saldo || 0 }); nc.nombre = ''; nc.saldo = 0; msg.cuentas = 'Cuenta creada.'; await recargar() }
  catch { err.cuentas = 'No se pudo crear.'; }
  finally { busy.cuentas = false }
}
async function dividirCuenta() {
  busy.cuentas = true; err.cuentas = ''; msg.cuentas = ''
  try {
    await api.post('/cuentas/dividir', { origen_id: div.origen, nombre: div.nombre, monto: div.monto })
    div.origen = ''; div.nombre = ''; div.monto = null; msg.cuentas = 'Cuenta creada restando del origen.'
    await recargar()
  } catch (e: unknown) {
    const d = (e as { response?: { data?: { detail?: string } } }).response?.data?.detail
    err.cuentas = typeof d === 'string' ? d : 'No se pudo dividir (¿origen con movimientos o monto mayor?).'
  } finally { busy.cuentas = false }
}
async function borrarCuenta(id: string) {
  if (!(await confirmar({ titulo: '¿Borrar esta cuenta?', mensaje: 'Solo se pueden borrar cuentas vacías y sin movimientos.', ok: 'Borrar', peligro: true }))) return
  busy.cuentas = true; err.cuentas = ''
  try { await api.delete(`/cuentas/${id}`); await recargar(); toast.mostrar('Cuenta borrada') }
  catch { err.cuentas = 'No se puede borrar: transfiere o elimina movimientos primero.' }
  finally { busy.cuentas = false }
}
async function crearCat() {
  busy.cats = true; err.cats = ''
  try { await api.post('/categorias', { nombre: ncat.nombre, tipo: ncat.tipo, icono: 'tag' }); ncat.nombre = ''; await recargar() }
  catch { err.cats = 'Ya existe o datos inválidos.' }
  finally { busy.cats = false }
}
async function toggleCat(c: { id: string; activa: boolean }) {
  await api.patch(`/categorias/${c.id}`, { activa: !c.activa }); await recargar()
}
async function crearMetodo() {
  busy.metodos = true; err.metodos = ''
  try { await api.post('/metodos-pago', { nombre: nmet.value }); nmet.value = ''; await recargar() }
  catch { err.metodos = 'Ya existe o es inválido.' }
  finally { busy.metodos = false }
}
async function borrarMetodo(id: string) {
  try { await api.delete(`/metodos-pago/${id}`); await recargar() }
  catch { err.metodos = 'Tiene movimientos: no se puede borrar.' }
}
async function exportar() {
  busy.respaldo = true; err.respaldo = ''; msg.respaldo = ''
  try {
    const { data } = await api.get('/respaldo/export')
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' })
    const a = document.createElement('a')
    a.href = URL.createObjectURL(blob); a.download = 'ctd-respaldo.json'; a.click()
    msg.respaldo = 'Respaldo descargado.'
  } catch { err.respaldo = 'No se pudo exportar.' }
  finally { busy.respaldo = false }
}

// Descargar un blob del backend. Se usa la misma ruta para el Excel y el PDF:
// lo unico que cambia es el nombre del archivo, y el nombre debe venir del
// Content-Disposition del servidor para que el usuario reconozca su propio perfil.
function _bajar(blob: Blob, nombre: string) {
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url; a.download = nombre; a.click()
  // Sin revocar, cada descarga deja el blob colgado en memoria del navegador.
  setTimeout(() => URL.revokeObjectURL(url), 1000)
}
function _nombreDe(respuesta: { headers: Record<string, unknown> }, porDefecto: string) {
  const cd = String(respuesta.headers?.['content-disposition'] ?? '')
  const m = /filename\*=UTF-8''([^;]+)/i.exec(cd)
  return m ? decodeURIComponent(m[1]) : porDefecto
}
async function descargarExcel() {
  busy.excel = true; err.excel = ''; msg.excel = ''
  try {
    const r = await api.get('/documentos/excel', { responseType: 'blob' })
    _bajar(r.data, _nombreDe(r, 'ctd.xlsx'))
    msg.excel = 'Excel descargado.'
  } catch (e: any) {
    err.excel = e?.response?.status === 402
      ? 'El Excel es de PRO. Para respaldar gratis, usa el JSON de abajo.'
      : 'No se pudo generar el Excel.'
  } finally { busy.excel = false }
}
async function descargarPdf() {
  busy.pdf = true; err.excel = ''; msg.excel = ''
  try {
    const r = await api.get('/documentos/reporte.pdf', { responseType: 'blob' })
    _bajar(r.data, _nombreDe(r, 'informe.pdf'))
    msg.excel = 'Informe descargado.'
  } catch (e: any) {
    err.excel = e?.response?.status === 402
      ? 'El informe en PDF es de PRO. Activa tu plan para descargarlo.'
      : 'No se pudo generar el informe.'
  } finally { busy.pdf = false }
}
async function importarExcel(ev: Event) {
  const f = (ev.target as HTMLInputElement).files?.[0]
  if (!f) return
  busy.respaldo = true; err.excel = ''; msg.excel = ''
  try {
    const fd = new FormData()
    fd.append('archivo', f)
    const { data } = await api.post('/documentos/importar-excel', fd)
    const detalle = data.errores?.length ? ` Con ${data.errores.length} avisos.` : ''
    msg.excel = `Entraron ${data.creados}, se omitieron ${data.omitidos_duplicados} repetidos.${detalle}`
    await recargar()
  } catch (e: any) {
    // El backend responde el motivo exacto ("la fecha 'el jueves' no se
    // entiende"), que es justo lo que el usuario necesita para arreglar el archivo.
    err.excel = e?.response?.data?.detail ?? 'No se pudo leer el archivo.'
  } finally {
    busy.respaldo = false
    ;(ev.target as HTMLInputElement).value = ''
  }
}
async function importar(ev: Event) {
  const f = (ev.target as HTMLInputElement).files?.[0]
  if (!f) return
  busy.respaldo = true; err.respaldo = ''; msg.respaldo = ''
  try {
    const payload = JSON.parse(await f.text())
    const { data } = await api.post('/respaldo/import', payload, { params: { modo: impModo.value } })
    msg.respaldo = `Importados ${data.creados}, omitidos ${data.omitidos_duplicados}.`
    await recargar()
  } catch { err.respaldo = 'Archivo inválido.' }
  finally { busy.respaldo = false }
}
async function activar2fa() {
  busy.twofa = true; err.twofa = ''
  try {
    await api.post('/auth/2fa/solicitar', { correo: me.value.correo })
    router.push({ path: '/2fa', query: { modo: 'activar' } })
  } catch (e: unknown) {
    const d = (e as { response?: { data?: { detail?: string } } }).response?.data?.detail
    err.twofa = d ?? 'No se pudo enviar el código.'
  } finally { busy.twofa = false }
}
async function desactivar2fa() {
  busy.twofa = true
  try { await api.post('/auth/2fa/desactivar'); twofa.value = false }
  finally { busy.twofa = false }
}
async function listarSesiones() {
  busy.sesiones = true; err.sesiones = ''
  try {
    const { data } = await api.get('/auth/sesiones')
    sesiones.value = data
  } catch (e: any) {
    err.sesiones = e?.response?.data?.detail ?? 'No se pudieron cargar los dispositivos.'
  } finally { busy.sesiones = false }
}

async function revocarSesion(id: string) {
  if (!(await confirmar({ titulo: '¿Revocar esta sesión?', mensaje: 'El dispositivo tendrá que iniciar sesión de nuevo para seguir usando la app.', ok: 'Revocar', peligro: true }))) return
  busy.sesiones = true; err.sesiones = ''
  try {
    await api.delete(`/auth/sesiones/${id}`)
    sesiones.value = sesiones.value.filter((s) => s.id !== id)
    toast.mostrar('Sesión revocada')
  } catch (e: any) {
    err.sesiones = e?.response?.data?.detail ?? 'No se pudo revocar la sesión.'
  } finally { busy.sesiones = false }
}

async function logout() { busy.logout = true; await auth.logout(); router.push('/') }
async function reiniciar() {
  busy.reset = true; err.reset = ''
  try {
    await api.post('/auth/cuenta/reiniciar', null, { params: { confirm: true } })
    auth.setOnboarding(false)
    router.push('/onboarding')
  } catch { err.reset = 'No se pudo reiniciar.'; armado.value = false }
  finally { busy.reset = false }
}
async function buscarUpdate() {
  busy.update = true
  msgUpdate.value = 'Buscando…'
  await buscar()
  setTimeout(() => {
    busy.update = false
    msgUpdate.value = hayUpdate.value ? 'Hay una versión nueva: usa el banner.' : 'Estás al día.'
  }, 4500)
}

onMounted(async () => {
  rescatarInstall()
  api.get('/auth/paises').then(({ data }) => { catalogoPaises.value = data.items }).catch(() => {})
  await recargar()
})
watch(open, (val) => { if (val === 'dispositivos') void listarSesiones() })
</script>

<style>
.eyebrow{margin:18px 0 6px}
.item{display:flex;justify-content:space-between;align-items:center;gap:8px;width:100%;min-height:48px;padding:12px 16px;border:0;border-bottom:1px solid var(--line);background:none;font:inherit;color:inherit;text-align:left;cursor:pointer}
.item small{color:var(--ink-soft);font-size:12px}
.panel{display:grid;gap:10px;padding:12px 16px 16px;border-bottom:1px solid var(--line)}
.row2{display:flex;gap:8px;flex-wrap:wrap}
.row2 .input,.row2 .chip{flex:1;min-width:120px}
.line{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:8px 0;border-bottom:1px dashed var(--line)}
.line small{color:var(--ink-soft);font-size:12px}
/* .chip vive en tokens.css */
.pro-enlace { display: inline; margin-left: 4px; padding: 0; font-weight: 700; color: var(--mint-text); }
.ok{color:var(--mint-text);font-size:13px}
.sub{font-size:13px;color:var(--ink-soft)}
.btn-logout{margin-top:16px;width:100%;min-height:44px;padding:14px;border-radius:14px;background:var(--surface);color:var(--danger-text);border:1px solid var(--danger);font-weight:800;cursor:pointer}
.btn-logout:disabled{opacity:.6;cursor:wait}
.candado{display:flex;gap:6px;align-items:flex-start;margin:0;color:var(--warning-text);opacity:1;font-size:12.5px;line-height:1.45}
.candado i{margin-top:2px;flex:none}
.tour-item{align-items:center;cursor:default}
.tour-item small{display:block;color:var(--ink-soft);font-size:12px;margin-top:2px}
/* Sin min-width:0 el <span> no baja de su ancho intrinseco y el texto se
   recorta en vez de envolver; el boton conserva su ancho con .mini{flex:none}. */
.tour-text{min-width:0}
.mini{min-height:44px;padding:7px 14px;font-size:13px;flex:none}
</style>
