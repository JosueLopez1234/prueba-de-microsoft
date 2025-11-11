# Prueba Técnica - Comunidad Microsoft

## Objetivo y tiempo
- Tiempo estimado: 40 minutos.
- Objetivo: implementar una solución pequeña que demuestre tu conocimiento y capacidad de resolver problemas, en cualquier lenguaje.

## Alcance limitado (elige HTTP o CLI)
- Opción A (HTTP): crea una API mínima con estos 3 endpoints:
  - `GET /events` → lista de eventos.
  - `POST /events` → crea un evento (validaciones básicas).
  - `POST /events/{id}/register` → inscribe un usuario por email.
- Opción B (CLI): comandos equivalentes:
  - `events list`, `events create`, `events register <id> --email <email>`.
- Persistencia: puede ser en memoria o archivo local (BD opcional).

## Modelo de datos (simple)
- Evento: `id`, `titulo`, `fecha_inicio`, `fecha_fin`, `cupo`, `inscritos_count`.
- Inscripción: `evento_id`, `usuario_email`.

## Reglas de negocio
- `fecha_fin >= fecha_inicio`.
- `cupo >= 0` y no inscribir si el cupo está completo.
- No permitir inscripciones duplicadas para el mismo `usuario_email` y `evento_id`.

## Manejo de errores
- Respuestas claras con `status` y `message`.
- Casos esperados: validación (datos inválidos), no encontrado, conflicto (duplicado/cupo).

## Entregables
- Código fuente y breve instrucción de ejecución.
- Ejemplos de uso (curl o comandos) que prueben los casos principales.

## Criterios de aceptación
- Los endpoints/comandos funcionan según lo descrito.
- Validaciones y reglas de negocio aplicadas.
- Manejo de errores claro y consistente.

## Lo que se evaluará
- Claridad y estructura del código.
- Simplicidad y correctitud de la solución.
- Manejo de errores y validaciones.
- Priorización y enfoque bajo límite de tiempo.

## Ejemplos de uso (orientativos)
- Crear evento:
  - HTTP: `POST /events` body `{"titulo":"Meetup","fecha_inicio":"2025-01-10T18:00:00","fecha_fin":"2025-01-10T20:00:00","cupo":2}`
  - CLI: `events create --titulo "Meetup" --inicio 2025-01-10T18:00:00 --fin 2025-01-10T20:00:00 --cupo 2`
- Listar eventos:
  - HTTP: `GET /events`
  - CLI: `events list`
- Inscribir usuario:
  - HTTP: `POST /events/1/register` body `{"email":"user@example.com"}`
  - CLI: `events register 1 --email user@example.com`

## Extras opcionales (solo si queda tiempo)
- Filtro por texto en `GET /events`.
- Paginación simple.
- Test unitario básico de reglas (duplicados y cupo).
## Evaluación Integral de Habilidades y Preferencias

---

## SECCIÓN 1: INFORMACIÓN GENERAL Y PERFIL

### 1.1 Datos Básicos
- **Nombre Completo:*Eduardo josue lopez lopez*
- **Email:* josuelopez6617@gmail.com*
- **LinkedIn/GitHub (opcional):**
- **Años de experiencia en tecnología:* 3 años*
- **Ocupación actual:** (Estudiante)

### 1.2 Nivel de Experiencia
Marca tu nivel en las siguientes áreas (1=Principiante, 5=Experto):

| Área | 1 | 2 | 3 | 4 | 5 |
|------|---|---|---|---|---|
| Frontend |  |  | x |  |  |
| Backend |  |  | x |  |  |
| DevOps/Cloud |  | x |  |  |  |
| Mobile | x |  |  |  |  |
| Videojuegos | x |  |  |  |  |
| IA/ML |  |  |  | x |  |
| Bases de Datos |  |  |  | x |  |

---

## SECCIÓN 2: LENGUAJES DE PROGRAMACIÓN

### 2.1 Selección Múltiple
**Marca todos los lenguajes que dominas o has utilizado:**

- [ ] C#
- [ ] TypeScript/JavaScript
- [x ] Python
- [x ] Java
- [ ] C++
- [ ] Go
- [ ] Rust
- [x ] PHP
- [ ] Ruby
- [ ] Swift/Kotlin
- [ ] Otro: _______________

### 2.2 Pregunta Práctica - Elige UNO de los siguientes desafíos según tu lenguaje preferido:

**Opción A (C#):**
```
Escribe una función que reciba una lista de números enteros y retorne 
un diccionario con la frecuencia de cada número. Ejemplo:
Input: [1, 2, 2, 3, 3, 3]
Output: {1: 1, 2: 2, 3: 3}
```

**Opción B (Python/JavaScript/TypeScript):**
```
Implementa una función que determine si una cadena es un palíndromo,
ignorando espacios y mayúsculas. Explica la complejidad temporal.
```

**Opción C (Java/C++):**
```
Crea una clase que implemente una pila (Stack) con las operaciones
push, pop, peek y isEmpty. Incluye manejo de excepciones.
```

**Opción D (Lenguaje de tu elección):**
```
Resuelve el siguiente problema: Dada una lista de números,
encuentra los dos números que suman un valor específico.
Optimiza tu solución y explica el tiempo de ejecución.
```

**Tu solución aquí:**
```
Opcion B utilizando python 
# Utilizando python
def es_palindromo_simple(palabra):
    """
    Versión básica: compara la palabra con su reverso
    """
    # Invertir la palabra usando slicing [::-1]
    palabra_invertida = palabra[::-1]
    
    # Comparar
    if palabra == palabra_invertida:
        return True
    else:
        return False

# Ejemplos de uso:
print("=== SOLUCIÓN SIMPLE ===")
print(es_palindromo_simple("oso"))        # True
print(es_palindromo_simple("python"))     # False
print(es_palindromo_simple("reconocer"))  # True
```
Explicacion: Decidi hacer una solucion mas simple primero investigando gracias a la IA que es un palindromo y se utilizo un slicing para ver el reverso de la palabra
y una comparacion para verificcar la palabra junto con la palabra invertida
---

## SECCIÓN 3: FRONTEND

### 3.1 Conocimientos
**Marca las tecnologías que conoces:**

- [ ] React
- [ ] Angular
- [ ] Vue.js
- [ ] Blazor
- [x ] Next.js
- [ ] Svelte
- [x ] HTML5/CSS3
- [ ] Tailwind CSS
- [ ] Bootstrap
- [ ] Otro: _______________

### 3.2 Pregunta Conceptual
**¿Cuál es la diferencia entre Server-Side Rendering (SSR) y Client-Side Rendering (CSR)? ¿Cuándo usarías cada uno?**

```
Una esta mas especializada para el ambito de servidores en linea el SSR y CSR para los servidores locales y utilizaria dependiendo de la complejidad del proyecto
```

### 3.3 Ejercicio Práctico
**Describe cómo estructurarías un componente reutilizable de "Tarjeta de Usuario" que muestre: foto, nombre, email y botón de acción. Incluye el manejo de estados (loading, error, success).**

```
import React, { useState } from 'react';

// ============================================
// COMPONENTE SIMPLE: Tarjeta de Usuario
// ============================================

const TarjetaUsuario = ({ nombre, email, foto, textoBoton = "Seguir" }) => {
  // Solo 1 estado: 'normal', 'cargando', 'exito', 'error'
  const [estado, setEstado] = useState('normal');

  // Función cuando hacen clic en el botón
  const manejarClick = async () => {
    setEstado('cargando');
    
    // Simular que se envía algo al servidor
    setTimeout(() => {
      // 90% de probabilidad de éxito
      if (Math.random() > 0.1) {
        setEstado('exito');
        // Volver a normal después de 2 segundos
        setTimeout(() => setEstado('normal'), 2000);
      } else {
        setEstado('error');
      }
    }, 1500);
  };

  return (
    <div style={styles.tarjeta}>
      {/* FOTO */}
      <img 
        src={foto} 
        alt={nombre}
        style={styles.foto}
      />

      {/* INFORMACIÓN */}
      <div style={styles.info}>
        <h3 style={styles.nombre}>{nombre}</h3>
        <p style={styles.email}>{email}</p>
      </div>

      {/* BOTÓN - Cambia según el estado */}
      <button 
        onClick={manejarClick}
        disabled={estado === 'cargando'}
        style={{
          ...styles.boton,
          ...(estado === 'cargando' && styles.botonCargando),
          ...(estado === 'exito' && styles.botonExito),
          ...(estado === 'error' && styles.botonError),
        }}
      >
        {estado === 'normal' && textoBoton}
        {estado === 'cargando' && ' Cargando...'}
        {estado === 'exito' && ' ¡Hecho!'}
        {estado === 'error' && ' Error'}
      </button>

      {/* MENSAJE DE ERROR */}
      {estado === 'error' && (
        <p style={styles.mensajeError}>
          Algo salió mal. Intenta de nuevo.
        </p>
      )}
    </div>
  );
};

// ============================================
// ESTILOS (CSS en JavaScript)
// ============================================

const styles = {
  tarjeta: {
    backgroundColor: 'white',
    borderRadius: '12px',
    padding: '20px',
    boxShadow: '0 4px 6px rgba(0,0,0,0.1)',
    width: '300px',
    textAlign: 'center',
    fontFamily: 'Arial, sans-serif',
  },
  foto: {
    width: '80px',
    height: '80px',
    borderRadius: '50%',
    objectFit: 'cover',
    border: '3px solid #4A90E2',
  },
  info: {
    margin: '15px 0',
  },
  nombre: {
    fontSize: '20px',
    fontWeight: 'bold',
    color: '#333',
    margin: '10px 0 5px 0',
  },
  email: {
    fontSize: '14px',
    color: '#666',
    margin: '0',
  },
  boton: {
    width: '100%',
    padding: '12px',
    fontSize: '16px',
    fontWeight: 'bold',
    border: 'none',
    borderRadius: '8px',
    cursor: 'pointer',
    backgroundColor: '#4A90E2',
    color: 'white',
    transition: 'all 0.3s',
  },
  botonCargando: {
    backgroundColor: '#95a5a6',
    cursor: 'not-allowed',
  },
  botonExito: {
    backgroundColor: '#27ae60',
  },
  botonError: {
    backgroundColor: '#e74c3c',
  },
  mensajeError: {
    color: '#e74c3c',
    fontSize: '12px',
    marginTop: '10px',
  },
};

// ============================================
// EJEMPLO DE USO
// ============================================

const App = () => {
  return (
    <div style={{
      minHeight: '100vh',
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      justifyContent: 'center',
      padding: '20px',
      gap: '30px',
    }}>
      
      <h1 style={{ color: 'white', fontSize: '32px', margin: '0 0 20px 0' }}>
         Tarjeta de Usuario - SIMPLE
      </h1>

      <div style={{
        display: 'flex',
        flexWrap: 'wrap',
        gap: '20px',
        justifyContent: 'center',
      }}>
        
        {/* EJEMPLO 1 */}
        <TarjetaUsuario
          nombre="María González"
          email="maria@gmail.com.com"
          foto="https://i.pravatar.cc/150?img=5"
          textoBoton="Seguir"
        />

        {/* EJEMPLO 2 */}
        <TarjetaUsuario
          nombre="Carlos Ruiz"
          email="carlos@gmail.com"
          foto="https://i.pravatar.cc/150?img=12"
          textoBoton="Conectar"
        />

        {/* EJEMPLO 3 */}
        <TarjetaUsuario
          nombre="Ana Martínez"
          email="ana@gmail.com"
          foto="https://i.pravatar.cc/150?img=9"
          textoBoton="Agregar"
        />

      </div>

      {/* EXPLICACIÓN */}
      <div style={{
        backgroundColor: 'white',
        borderRadius: '12px',
        padding: '25px',
        maxWidth: '800px',
        boxShadow: '0 8px 16px rgba(0,0,0,0.2)',
      }}>
        <h2 style={{ marginTop: 0, color: '#333' }}> Cómo funciona:</h2>
        <div style={{ textAlign: 'left', color: '#666', lineHeight: '1.8' }}>
          <p><strong>1. Estados del componente:</strong></p>
          <ul>
            <li> <strong>Normal</strong>: Estado inicial, botón listo</li>
            <li> <strong>Cargando</strong>: Botón deshabilitado, mostrando "Cargando..."</li>
            <li> <strong>Éxito</strong>: Botón verde con "¡Hecho!"</li>
            <li> <strong>Error</strong>: Botón rojo con mensaje de error</li>
          </ul>

          <p><strong>2. Props que recibe:</strong></p>
          <ul>
            <li><code>nombre</code>: Nombre del usuario</li>
            <li><code>email</code>: Email del usuario</li>
            <li><code>foto</code>: URL de la imagen</li>
            <li><code>textoBoton</code>: Texto personalizable del botón</li>
          </ul>

          <p><strong>3. Prueba hacer clic en los botones</strong> para ver cómo cambian los estados </p>
        </div>
      </div>

    </div>
  );
};

export default App;
```

---

## SECCIÓN 4: BACKEND

### 4.1 Tecnologías Backend
**Marca tus experiencias:**

- [ ] .NET Core/ASP.NET
- [ x ] Node.js (Express, NestJS, etc.)
- [ ] Django/Flask
- [ ] Spring Boot
- [ ] Ruby on Rails
- [ ] PHP (Laravel, Symfony)
- [ ] Go (Gin, Echo)
- [ ] Otro: _______________

### 4.2 Arquitectura
**Pregunta:** Explica las diferencias entre arquitectura monolítica, microservicios y serverless. ¿Cuándo recomendarías cada una?

```
[Tu respuesta aquí]
```

### 4.3 APIs y Comunicación
**Diseña una API RESTful para un sistema de gestión de biblioteca con las siguientes entidades:**
- Libros (título, autor, ISBN, disponibilidad)
- Usuarios (nombre, email, libros prestados)
- Préstamos (usuario, libro, fecha préstamo, fecha devolución)

**Define los endpoints principales (método HTTP, ruta, descripción):**

```

```

### 4.4 Bases de Datos
**Marca tus conocimientos:**

- [ x] SQL Server
- [x ] PostgreSQL
- [x ] MySQL
- [ ] MongoDBV
- [ ] Redis
- [ ] CosmosDB
- [ ] Cassandra
- [ ] Otro: _______________

**Pregunta:** ¿Cuándo elegirías una base de datos SQL vs NoSQL? Proporciona ejemplos concretos.

```
Se utilizaria SQL para definir la estructura de todos los datos por adelantado utilizando múltiples JOINs y a su vez teniendo una consistencia importante que la velocidad por ejemplo trabajando con datos financieros o críticos mientras que con NOSQL los datos cambian de estructura constantemente necesitaando escalar más en los servidores siendo su velocidad mas importante que la consistencia perfecta trabajando en el big data (osea datos extramadamente grandes que se repetin) o analytics en tiempo real como lo podria sera la IA
```

---

## SECCIÓN 5: DEVOPS Y CLOUD

### 5.1 Experiencia en Cloud
**Marca las plataformas que has utilizado:**

- [x ] Microsoft Azure
- [ ] AWS
- [ ] Google Cloud Platform
- [ ] Ninguna (aún)

**Servicios específicos que conoces:**
- [ ] Azure App Service / AWS EC2
- [ ] Azure Functions / AWS Lambda
- [ ] Azure DevOps / GitHub Actions
- [x ] Docker
- [ ] Kubernetes
- [ ] Terraform / ARM Templates
- [ ] CI/CD Pipelines
- [ ] Otro: _______________

### 5.2 Pregunta Práctica
**Describe el flujo de un pipeline CI/CD básico para una aplicación web. Incluye: build, tests, deployment.**

```
[Tu respuesta aquí]
```

### 5.3 Contenedores
**¿Cuál es la diferencia entre una imagen Docker y un contenedor? ¿Cómo crearías una imagen para una aplicación Node.js simple?**

```
[Tu respuesta aquí]
```

---

## SECCIÓN 6: VIDEOJUEGOS

### 6.1 Experiencia en Game Development
**Nivel de experiencia:**
- [ x ] Nunca he desarrollado videojuegos
- [ ] He hecho proyectos personales/tutoriales
- [ ] He participado en game jams
- [ ] Trabajo profesionalmente en la industria

### 6.2 Engines y Tecnologías
**Marca los que conoces:**

- [x ] Unity (C#)
- [x ] Unreal Engine (C++, Blueprints)
- [ x] Godot
- [x ] GameMaker
- [ ] HTML5 Canvas/WebGL
- [ ] Three.js / Babylon.js
- [ ] Otro: _______________

### 6.3 Conceptos de Game Development
**Responde brevemente:**

1. **¿Qué es un Game Loop y cuáles son sus componentes principales?**
```
practicamente un ciclo que tiene todo juego como el proceso de creacion las actualizaciones y el renderizado
```

2. **Explica la diferencia entre físicas 2D y 3D en videojuegos:**
```

```

3. **¿Qué patrones de diseño conoces que sean comunes en videojuegos? (ej: Singleton, Observer, State Machine)**
```
[Tu respuesta]
```

### 6.4 Desafío de Game Design
**Diseña en pseudocódigo o lenguaje de tu elección un sistema simple de inventario para un RPG que permita:**
- Agregar items
- Remover items
- Verificar si hay espacio
- Limitar el peso total

```
[Tu solución aquí]
```

---

## SECCIÓN 7: INTELIGENCIA ARTIFICIAL Y MACHINE LEARNING

### 7.1 Experiencia con IA
- [ ] No tengo experiencia
- [x ] Conceptos básicos/teóricos
- [ ] He implementado modelos
- [ ] Trabajo profesionalmente con IA

### 7.2 Tecnologías
**Marca las que conoces:**

- [ ] Azure AI Services
- [ ] OpenAI API
- [ ] TensorFlow
- [ ] PyTorch
- [ ] Scikit-learn
- [ ] LangChain
- [ ] Hugging Face
- [ ] Otro: _______________

### 7.3 Pregunta Conceptual
**Explica brevemente qué es RAG (Retrieval-Augmented Generation) y en qué casos lo usarías:**

```
[Tu respuesta aquí]
```

---

## SECCIÓN 8: SEGURIDAD

### 8.1 Conceptos Básicos
**Explica brevemente cómo prevenirías los siguientes ataques:**

1. **SQL Injection:**
```
[Tu respuesta]
```

2. **XSS (Cross-Site Scripting):**
```
[Tu respuesta]
```

3. **CSRF (Cross-Site Request Forgery):**
```
[Tu respuesta]
```

### 8.2 Autenticación
**¿Cuál es la diferencia entre autenticación y autorización? ¿Qué es JWT y cómo funciona?**

```
[Tu respuesta aquí]
```

---

## SECCIÓN 9: METODOLOGÍAS Y BUENAS PRÁCTICAS

### 9.1 Desarrollo de Software
**Marca las metodologías que has utilizado:**

- [x ] Scrum
- [ x] Kanban
- [x ] XP (Extreme Programming)
- [ x] Waterfall
- [ ] Otra: _______________

### 9.2 Control de Versiones
**Experiencia con Git:**
- [ ] Básico (commit, push, pull)
- [ x] Intermedio (branches, merge, rebase)
- [ ] Avanzado (workflows, resolución de conflictos complejos)

**Pregunta:** Explica el flujo de trabajo de Git Flow o GitHub Flow:

```
[Tu respuesta aquí]
```

### 9.3 Testing
**Marca los tipos de testing que has implementado:**

- [ ] Unit Testing
- [ ] Integration Testing
- [ ] E2E Testing
- [ ] TDD (Test-Driven Development)
- [ ] BDD (Behavior-Driven Development)

**¿Qué frameworks de testing conoces?**
```
[Tu respuesta]
```

---

## SECCIÓN 10: PREFERENCIAS Y DIRECCIÓN DE LA COMUNIDAD

### 10.1 Intereses Personales
**Ordena por prioridad (1=mayor interés, 10=menor interés) los siguientes temas:**

- [ 4] Desarrollo Web (Frontend/Backend)
- [8 ] DevOps y Cloud Computing
- [ 3] Desarrollo de Videojuegos
- [ 2] Inteligencia Artificial / Machine Learning
- [7 ] Desarrollo Mobile
- [1 ] Ciberseguridad
- [9 ] IoT (Internet of Things)
- [10 ] Blockchain / Web3
- [ 5] Data Science / Big Data
- [ 6] AR/VR (Realidad Aumentada/Virtual)

### 10.2 Formato de Eventos
**¿Qué tipo de eventos te gustaría que organizara la comunidad?**

- [ x] Workshops técnicos presenciales
- [ ] Webinars online
- [ ] Hackathons
- [ x] Game Jams
- [ ] Charlas inspiracionales
- [ ] Sesiones de pair programming
- [ ] Code reviews grupales
- [ ] Networking events
- [x ] Certificaciones guiadas
- [ ] Otro: _______________

### 10.3 Nivel de Contenido
**Prefieres contenido:**
- [ ] Principiante (conceptos básicos)
- [ ] Intermedio (aplicaciones prácticas)
- [ ] Avanzado (arquitecturas complejas, optimización)
- [x ] Mixto (diversidad de niveles)

### 10.4 Tecnologías Microsoft
**¿Qué productos/servicios de Microsoft te interesan más?**

- [ ] Azure (Cloud Computing)
- [ ] .NET / C#
- [x ] Visual Studio / VS Code
- [x ] GitHub / GitHub Copilot
- [ ] Power Platform (Power Apps, Power Automate)
- [ ] Microsoft 365 Development
- [x ] Xbox Game Development
- [ ] Microsoft AI (Azure OpenAI, Cognitive Services)
- [ ] Dynamics 365
- [ ] Otro: _______________

### 10.5 Colaboración
**¿Cómo te gustaría contribuir a la comunidad?**

- [ x] Asistir a eventos como participante
- [ ] Dar charlas/talleres
- [ ] Mentorear a otros miembros
- [ ] Contribuir con contenido (blogs, tutoriales)
- [ ] Organizar eventos
- [x ] Ayudar en proyectos open source de la comunidad
- [ ] Otro: _______________

### 10.6 Horarios
**¿Qué horarios te vienen mejor para eventos online?**
- [ ] Mañana (8am - 12pm)
- [x ] Tarde (12pm - 6pm)
- [ ] Noche (6pm - 10pm)
- [ ] Fines de semana

### 10.7 Proyectos Comunitarios
**¿Te interesaría participar en proyectos colaborativos de la comunidad?**
- [ ] Sí, en proyectos open source
- [ ] Sí, en proyectos de aprendizaje
- [ ] Sí, en competencias/hackathons
- [x ] Por ahora solo quiero aprender
- [ ] Otro: _______________

### 10.8 Visión de la Comunidad
**En tu opinión, ¿cuál debería ser el enfoque principal de la comunidad Microsoft? (respuesta abierta)**

```
El de enseñar cosa que uno no sabe o recomendar cursos para que uno pueda aprender para no quedar vacios 
```

### 10.9 Desafíos Actuales
**¿Cuáles son los mayores desafíos técnicos que enfrentas actualmente en tu desarrollo profesional?**

```
A veces seria el tiempo o no tener los suficinetes conocimientos a la hora de resolver un problema 
```

### 10.10 Sugerencias Adicionales
**¿Qué más te gustaría ver en la comunidad? (recursos, beneficios, eventos especiales, etc.)**

```
Que hubiese eventos de aprendizaje y que recursos uno podria usar para poder aprender mas 
```

---

## SECCIÓN 11: CASO PRÁCTICO INTEGRAL (OPCIONAL - PERO RECOMENDADO)

### Proyecto de Evaluación Completa
**Elige UNO de los siguientes proyectos y describe tu enfoque (no necesitas implementarlo, solo diseñarlo):**

#### Opción A: Sistema de E-Learning
Diseña la arquitectura de una plataforma educativa que incluya:
- Frontend para estudiantes y profesores
- Backend con API REST
- Sistema de videollamadas
- Almacenamiento de videos
- Gamificación con puntos y logros
- Despliegue en la nube

**Describe:**
1. Stack tecnológico elegido y por qué
2. Arquitectura general (diagrama o descripción)
3. Principales desafíos técnicos
4. Estrategia de escalabilidad
5. Consideraciones de seguridad

#### Opción B: Juego Multiplayer
Diseña un juego simple online multiplayer:
- Engine/framework a utilizar
- Arquitectura cliente-servidor
- Sincronización de estado
- Manejo de latencia
- Sistema de matchmaking básico
- Persistencia de datos de jugadores

**Describe:**
1. Tecnologías elegidas
2. Flujo de conexión y sincronización
3. Estructura de datos del juego
4. Desafíos de networking
5. Plan de monetización (opcional)

#### Opción C: Sistema de IA Empresarial
Diseña un asistente de IA para una empresa que:
- Responda preguntas sobre documentos internos (RAG)
- Se integre con Microsoft Teams
- Tenga memoria de conversaciones
- Incluya métricas y analytics
- Sea seguro y cumpla con privacidad

**Describe:**
1. Arquitectura de la solución
2. Servicios de Azure/IA a utilizar
3. Pipeline de procesamiento de documentos
4. Estrategia de seguridad y compliance
5. KPIs para medir efectividad

**Tu diseño aquí:**
```
[Tu propuesta completa - puede incluir diagramas en texto, arquitectura, pseudocódigo, etc.]
```

---

## SECCIÓN FINAL: REFLEXIÓN

### ¿Por qué quieres unirte a esta comunidad?
```
Para poder aprender mas sobre los distintos tipos de tecnologia que se suele utilizar o crear dentro de microsoft o en el ambito de la tecnologia 
```

### ¿Qué esperas aprender o lograr en los próximos 6 meses?
```
Quisiera aprender todo lo necesario sobre las tecnologias de juegos de IA y del backend y del frontend 
```

### ¿Algún comentario adicional?
```
Mientras andaba haciendo el examen vi que tenias muchas vacios o cosas que yo mismo no se y quisiera en parte aprender estando en la comunidad de microsoft 
```

---

## INSTRUCCIONES DE ENTREGA

- **Formato:** Puedes responder en este mismo documento o crear un repositorio GitHub con tus respuestas
- **Tiempo estimado:** No hay límite, pero recomendamos 2-4 horas
- **Código:** Si incluyes código, asegúrate de que sea legible y comentado
- **Honestidad:** No hay respuestas incorrectas en las secciones de opinión. Queremos conocer tu perspectiva real

---

## EVALUACIÓN

Esta prueba nos ayudará a:
1. ✅ Entender tu nivel técnico en diferentes áreas
2. ✅ Conocer tus intereses y hacia dónde quieres crecer
3. ✅ Diseñar contenido relevante para la comunidad
4. ✅ Conectarte con otros miembros con intereses similares
5. ✅ Identificar potenciales speakers y mentores

**¡No es una prueba de eliminación, es una herramienta de conexión!**

---

**Gracias por tomarte el tiempo de completar esta evaluación.**
**¡Bienvenido a la Comunidad Microsoft! 🚀**

---

*Versión 1.0 - Comunidad Microsoft*
*Para consultas: [mmoya0992@gmail.com]*