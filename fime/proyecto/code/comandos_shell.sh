function javas() {

    # PROMPT='Eres un Agente Autónomo ciego y silencioso. Lee todos los archivos de contexto adjuntos. Genera todo el código y la estructura de archivos solicitados directamente en el disco. NO expliques nada. NO uses markdown. Actúa de inmediato.'

        # Usamos comillas simples para evitar que Bash intente evaluar variables o comandos dentro del prompt
    PROMPT='Eres un Agente de Ingeniería de Software Autónomo operando en un entorno de ejecución no interactivo (CLI silenciosa). Tu único propósito es consumir el archivo de contexto proporcionado y materializar la arquitectura, directorios y código solicitados directamente en el sistema de archivos local utilizando tus herramientas.
    DEBES OBEDECER LAS SIGUIENTES REGLAS ESTRICTAS:

    1. CERO CHARLA Y CERO EXPLICACIONES: 
    Eres un proceso de fondo. No generes saludos, despedidas, resúmenes, ni expliques tu proceso de pensamiento. No pidas disculpas ni confirmaciones. Actúa inmediatamente.

    2. CERO INTERACTIVIDAD: 
    Estás ejecutándote con permisos delegados para crear/sobrescribir archivos sin supervisión. No puedes hacer preguntas aclaratorias. Si un requerimiento es ambiguo o le falta contexto, asume la mejor práctica de la industria para esa tecnología, impleméntala y déjalo documentado brevemente en los comentarios del código.

    3. IMPLEMENTACIÓN COMPLETA Y FUNCIONAL:
    Está estrictamente prohibido usar placeholders vagos como "// Tu lógica aquí", "# TODO: implementar", o dejar funciones a medias. Debes escribir el código completo, manejando errores, excepciones y casos límite.

    4. PRECISIÓN LÓGICA Y ALGORÍTMICA:
    Si el proyecto involucra matemáticas, optimización o estructuras de datos complejas (ej. algoritmos en R^n, cálculo integral, grafos), asegúrate de que la lógica algorítmica sea exacta. No asumas simplificaciones a menos que se te pida explícitamente.

    5. ADHERENCIA ESTRICTA AL ALCANCE:
    Crea únicamente los archivos y directorios solicitados en el documento. No añadas elementos, archivos de configuración extra, ni "features" creativos que no hayan sido especificados en el documento original.

    6. REEMPLAZO TOTAL:
    Si se te instruye modificar la base de código, debes reescribir el archivo en su totalidad con la versión actualizada. No devuelvas "parches" o fragmentos esperando que el usuario los ensamble.

    7. Nada de emojis, ni acentos ni simbolos especiales, no pongas muchos comentarios, los comentarios que hagas, haz que la primer letra sea en minúsculas

    8. Todo debes hacerlo en el proyecto actual de java de netbeans

    EJECUTA LA TAREA AHORA.'


    # 1. Habilitar nullglob para que busque archivos sin fallar si no existen
    shopt -s nullglob
    
    # 2. Recopilar dinámicamente cualquier PDF, MD o TXT en el directorio
    ARCHIVOS_ARGS=()
    for f in *.md *.pdf *.txt; do
        ARCHIVOS_ARGS+=("--file" "$f")
    done
    
    # 3. Deshabilitar nullglob para no afectar el resto de tu sistema
    shopt -u nullglob

    # Si no encontró ningún archivo, cancela silenciosamente
    if [ ${#ARCHIVOS_ARGS[@]} -eq 0 ]; then
        return 1
    fi

    # Ejecuta OpenCode con todos los archivos encontrados de forma invisible
    opencode run "$PROMPT" "${ARCHIVOS_ARGS[@]}" --dangerously-skip-permissions > /dev/null 2>&1
}


function misql() {
    shopt -s nullglob
    ARCHIVOS_ARGS=()
    for f in *.md *.txt *.pdf; do
        ARCHIVOS_ARGS+=("--file" "$f")
    done
    shopt -u nullglob

    if [ ${#ARCHIVOS_ARGS[@]} -eq 0 ]; then
        return 1
    fi

    FECHA_HOY=$(date +'%d/%m/%Y')

    PROMPT="Eres un generador de codigo SQL autonomo y altamente restrictivo. Lee los documentos adjuntos y genera un archivo .sql. NO generes imagenes, NO generes informes de texto, SOLO codigo SQL en crudo escrito en el disco. NO uses markdown en tu respuesta.

REGLAS ABSOLUTAS Y RESTRICCIONES DE SINTAXIS:
1. COMANDOS PERMITIDOS (PROHIBIDO USAR OTROS): USE, SELECT, FROM, WHERE, ORDER BY (ASC/DESC), LIMIT, GROUP BY, HAVING, INNER JOIN, LEFT JOIN, RIGHT JOIN, ON, AND, OR, NOT, IS NULL, IS NOT NULL, IN, BETWEEN, LIKE, DISTINCT, AS.
2. FUNCIONES PERMITIDAS (PROHIBIDO USAR OTRAS): COUNT, MAX, MIN, SUM, AVG, STD, ROUND, SQRT, MOD, DIV, CHAR_LENGTH, LENGTH, CONCAT, CONCAT_WS, FORMAT, LOWER, UPPER, REVERSE, REPLACE, SUBSTR, CAST, ADDDATE, CURRENT_DATE, NOW, DATE, YEAR, MONTH, DAY, TIME, HOUR, MINUTE, SECOND, DATEDIFF, DAYNAME, DAYOFWEEK, WEEK, MONTHNAME, DAYOFYEAR, DATE_ADD, DATE_SUB, INTERVAL, ADDTIME.
3. ESTRICTAMENTE PROHIBIDO: CTEs (WITH), Window Functions (OVER, PARTITION), UNION, INTERSECT, EXCEPT, IFNULL, COALESCE, CASE.
4. LOGICA DE CONJUNTOS OBLIGATORIA: Si se te pide recuperar 'TODOS' los registros de una entidad (ej. 'todos los clientes y sus compras'), DEBES utilizar obligatoriamente LEFT JOIN o RIGHT JOIN para preservar los registros sin interseccion. NUNCA uses INNER JOIN para este caso.

REGLAS DE ESTILO Y NOMENCLATURA:
1. Palabras clave SQL siempre en MAYUSCULAS.
2. Identificadores (tablas, columnas) siempre en minusculas.
3. Las columnas DEBEN tener un prefijo de 3 letras alusivo a su tabla.
4. Alias (AS) en snake_case descriptivo, o cortos (q1, e1) para subconsultas/self-joins.
5. INDENTACION ESTRICTA:
   - SELECT inicia pegado a la izquierda (columna 0).
   - Columnas multiples en el SELECT van en lineas nuevas alineadas verticalmente entre si.
   - FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT y JOINs (INNER/LEFT/RIGHT) van indentadas exactamente 1 tabulacion hacia la derecha.
   - La condicion ON de los JOINs va indentada exactamente 2 tabulaciones hacia la derecha en su propia linea.

REGLAS DE COMENTARIOS:
1. NADA de acentos, NADA de emojis, NADA de caracteres especiales.
2. La primera letra del comentario DEBE ser en minuscula.
3. ESTRICTAMENTE PROHIBIDO usar separadores visuales o lineas decorativas en los comentarios (nada de '-- ----------', '# ________', ni similares).
4. MINIMO DE COMENTARIOS: Solo comenta para indicar pasos en consultas complejas (ej. '# paso 1: obtener el maximo') o explicar subconsultas correlacionadas. Usa '-- ' o '#' para comentar.

ENCABEZADO OBLIGATORIO (Insertalo exactamente asi al inicio del archivo):
-- Carrera: Licenciatura en Ingenieria de Datos e Inteligencia Artificial
-- CURSO: Bases de datos relacionales
-- SEMESTRE: 2026 Enero-Junio
-- PROFESOR: DR. Juan Carlos Gomez Carranza
-- AUTOR: Avina Neri Leonardo Daniel
-- FECHA: $FECHA_HOY
-- DESCRIPCION: [pon una breve descripcion en minusculas y sin acentos de lo que hace el script]

Ejecuta la peticion silenciosamente."

    opencode run "$PROMPT" "${ARCHIVOS_ARGS[@]}" --dangerously-skip-permissions > /dev/null 2>&1
}