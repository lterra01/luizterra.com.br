from __future__ import annotations

import html
import hashlib
import json
import textwrap
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qsl, quote, urlencode, urlsplit, urlunsplit

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from article_library import ARTICLE_LEADS, ARTICLE_UPDATES, NEW_ARTICLES, RELATED_OVERRIDES, SEO_OVERRIDES, SEO_UPDATE_DATES
from content_hub import ARTICLE_TAG_LABELS, CLUSTER_GUIDANCE, EXECUTIVE_BIO, TOPICS, TOPIC_BY_SLUG, UI
from ebook_content import EBOOK, EBOOK_COPY
from ebook_catalog import EBOOKS, COLLECTION_COPY, COLLECTION_ID, COLLECTION_PATH, BOOK_TITLES, DELIVERY_LANGUAGES
from mini_expert_content import CLUB, CLUB_COPY, MINI_EXPERT, MINI_EXPERT_COPY, MINI_EXPERT_PROMOTION
from commerce_content import FIVERR, FIVERR_COPY, BONUS_PATH, BONUS_COPY
from growth_content import GROWTH_PATH, GROWTH_MODIFIED, GROWTH_COPY, PDF_COPY, TRACKS, TRACK_BY_BOOK, article_track


ROOT = Path(__file__).resolve().parents[1]
CSS_URL = "/styles.css?v=" + hashlib.sha256((ROOT / "styles.css").read_bytes()).hexdigest()[:12]
SCRIPT_URL = "/script.js?v=" + hashlib.sha256((ROOT / "script.js").read_bytes()).hexdigest()[:12]
GROWTH_CSS_URL = "/growth.css?v=" + hashlib.sha256((ROOT / "growth.css").read_bytes()).hexdigest()[:12]
GROWTH_SCRIPT_URL = "/growth.js?v=" + hashlib.sha256((ROOT / "growth.js").read_bytes()).hexdigest()[:12]
GROWTH_PDF_URL = "/growth-pdf.js?v=" + hashlib.sha256((ROOT / "growth-pdf.js").read_bytes()).hexdigest()[:12]
PUBLIC = ROOT / "public"
IMAGES = PUBLIC / "images"
BASE_URL = "https://www.luizterra.com.br"
EMAIL = "contact@luizterra.com.br"
LINKEDIN = "https://linkedin.com/in/lterra"
PHOTO = IMAGES / "luiz-terra-executive.jpg"
DATE_PUBLISHED = "2026-07-03"
DATE_MODIFIED = "2026-11-01"
SEO_MODIFIED = "2026-11-01"
SCHEMA_DATE_CREATED = f"{DATE_PUBLISHED}T00:00:00-03:00"
SCHEMA_DATE_MODIFIED = f"{DATE_MODIFIED}T00:00:00-03:00"


META = {
    "en": {
        "lang": "en",
        "locale": "en_US",
        "path": "",
        "title": "Luiz Terra | International Sales Executive in Telecom, CX, BPO & AI",
        "description": "Luiz Terra: international sales executive with 28+ years in Telecom, CX, BPO, CCaaS and AI, developing markets and partnerships across four global regions.",
        "og_title": "Luiz Terra | Telecom, CX, BPO & AI Executive",
        "og_description": "International sales executive helping technology companies, telecom providers and contact center ecosystems expand through strategic partnerships and market-entry execution.",
    },
    "pt": {
        "lang": "pt-BR",
        "locale": "pt_BR",
        "path": "pt/",
        "title": "Luiz Terra | Executivo de Vendas em Telecom, CX, BPO e IA",
        "description": "Luiz Terra é executivo internacional de vendas com mais de 28 anos em Telecom, CX, BPO, CCaaS, SBC e IA na América Latina, América do Norte, Europa e África.",
        "og_title": "Luiz Terra | Executivo em Telecom, CX, BPO e IA",
        "og_description": "Executivo internacional de vendas que conecta tecnologia, telecomunicações e contact centers por meio de parcerias estratégicas e entrada em novos mercados.",
    },
    "es": {
        "lang": "es",
        "locale": "es_ES",
        "path": "es/",
        "title": "Luiz Terra | Ejecutivo de Ventas en Telecom, CX, BPO e IA",
        "description": "Luiz Terra es ejecutivo internacional de ventas con más de 28 años en Telecom, CX, BPO, CCaaS, SBC e IA en Latinoamérica, Norteamérica, Europa y África.",
        "og_title": "Luiz Terra | Ejecutivo en Telecom, CX, BPO e IA",
        "og_description": "Ejecutivo internacional de ventas que ayuda a empresas de tecnología, proveedores de telecomunicaciones y ecosistemas de contact center a expandirse mediante alianzas estratégicas y la entrada a nuevos mercados.",
    },
}


COPY = {
    "en": {
        "nav": ["Impact", "Expertise", "Insights", "Speaking", "Contact"],
        "hero_eyebrow": "São Paulo · LATAM · North America · Europe · Africa",
        "headline": "International Sales Executive in Telecom, CX, BPO & AI",
        "subheadline": "I help technology companies, telecom providers and contact center ecosystems expand internationally through strategic partnerships, enterprise sales and market-entry execution.",
        "support": "With 28+ years across LATAM, North America, Europe and Africa, my work connects telecom infrastructure, Contact Center as a Service (CCaaS), Session Border Controller (SBC), AI-powered Answering Machine Detection (AMD) and Business Process Outsourcing (BPO) operations into practical growth strategies.",
        "primary_cta": "Start a Strategic Conversation",
        "secondary_cta": "Connect on LinkedIn",
        "bio_cta": "View Executive Bio",
        "current_label": "Current Role",
        "current_text": "Open to strategic partnerships, market-entry conversations, speaking opportunities and executive networking across Telecom, Customer Experience (CX), BPO and AI.",
        "profile_label": "Executive Profile",
        "profile_title": "International growth at the intersection of telecom infrastructure, CX and AI.",
        "profile": [
            "Luiz Terra built his career from an early sales role at CelPlan Technologies into international commercial leadership across Telecom, IT, Customer Experience and contact center technology ecosystems.",
            "His work spans telecom operators, BPOs, Contact Center as a Service vendors, cloud communication platforms, integrators and regional partners. That perspective helps connect enterprise sales, market-entry execution and partner-led growth in markets with different buying behaviors.",
            "Today Luiz leads international sales at Khomp, with focus on SBC, VoIP/SIP, AI-powered AMD, omnichannel platforms and the international positioning of Brazilian telecom and AI technology.",
        ],
        "stats": ["Years in Telecom, IT and CX", "International Regions", "Landmark Telecom Deal"],
        "impact_label": "Selected Business Impact",
        "impact_title": "Commercial impact built through expansion, partnerships and infrastructure sales.",
        "career_title": "A reverse timeline of international commercial leadership.",
        "expertise_title": "Commercial depth across carrier infrastructure, CCaaS, BPO and AI positioning.",
        "insights_title": "Thought leadership topics for telecom, CX, BPO and AI growth conversations.",
        "read_more": "Read article",
        "speaking_label": "Speaking & Industry Presence",
        "speaking_title": "Industry conversations across telecom, CX, BPO, CCaaS and international GTM.",
        "speaking_intro": "Luiz has participated in international business meetings, partner events and industry conversations across LATAM, North America and Europe, with focus on Telecom, CX, BPO, CCaaS, SBC, AI-powered AMD and international go-to-market strategies.",
        "ecosystem_label": "Selected Ecosystem References Across Luiz Terra's Career",
        "ecosystem_title": "Professional context across international telecom, CX, BPO and technology ecosystems.",
        "ecosystem_intro": "Selected companies, platforms and market ecosystems encountered throughout Luiz Terra's international career in telecom, CX, BPO, contact centers and technology partnerships.",
        "ecosystem_disclaimer": "References shown for professional context only. They do not necessarily imply current commercial relationships, endorsements or formal partnerships.",
        "contact_label": "Strategic Conversations",
        "contact_title": "Interested in market-entry, partnerships or AI-powered contact center solutions?",
        "contact_lead": "Interested in strategic partnerships, market-entry discussions, telecom infrastructure, BPO technology ecosystems or AI-powered contact center solutions?",
        "footer": "Telecom | CX | BPO | AI | International Sales · São Paulo, Brazil",
        "article_back": "Back to insights",
        "share": "Share this article",
        "career_label": "Career",
        "expertise_label": "Expertise",
        "current_role": "Head of International Sales at Khomp",
        "ticker": ["Telecom Infrastructure", "Contact Center", "CCaaS", "SBC", "AI-powered AMD", "BPO Technology", "VoIP/SIP", "Strategic Partnerships", "LATAM", "North America", "Europe", "Africa"],
        "skills": ["International Sales", "Strategic Partnerships", "Market Entry", "SBC", "AI-powered AMD", "CCaaS", "BPO Ecosystem", "VoIP/SIP", "Cloud Telecom", "CRM & CX"],
        "focus": [
            ("Global SBC & Carrier Partnerships", "Building trust with operators, carriers and partners where infrastructure, reliability and sales timing matter."),
            ("AI in Contact Centers", "Positioning AMD and CCaaS capabilities for markets that demand measurable operational impact."),
            ("International Market Entry", "Opening and developing markets across North America, Europe, LATAM and Africa through channel-led execution."),
        ],
        "presence": [
            "Contact center and telecom events in LATAM",
            "International partner meetings across North America and Europe",
            "Executive discussions with BPOs, CCaaS vendors and telecom operators",
            "Topics: AI in contact centers, SBC strategy, cloud telecom, BPO technology partnerships and international GTM",
        ],
    },
    "pt": {
        "nav": ["Impacto", "Especialidades", "Análises", "Palestras", "Contato"],
        "hero_eyebrow": "São Paulo · América Latina · América do Norte · Europa · África",
        "headline": "Executivo Internacional de Vendas em Telecom, CX, BPO e IA",
        "subheadline": "Ajudo empresas de tecnologia, provedores de telecomunicações e ecossistemas de contact center a expandir sua atuação internacional por meio de parcerias estratégicas, vendas corporativas e entrada em novos mercados.",
        "support": "Com mais de 28 anos de experiência na América Latina, América do Norte, Europa e África, meu trabalho conecta infraestrutura de telecom, Contact Center as a Service (CCaaS), Session Border Controller (SBC), detecção de secretárias eletrônicas com IA (AMD) e operações de Business Process Outsourcing (BPO) em estratégias práticas de crescimento.",
        "primary_cta": "Iniciar Conversa Estratégica",
        "secondary_cta": "Conectar no LinkedIn",
        "bio_cta": "Ver Biografia Executiva",
        "current_label": "Função atual",
        "current_text": "Aberto a parcerias estratégicas, conversas sobre entrada em novos mercados, oportunidades como palestrante e networking executivo em Telecom, Customer Experience (CX), BPO e IA.",
        "profile_label": "Perfil Executivo",
        "profile_title": "Crescimento internacional na interseção entre infraestrutura de telecom, CX e IA.",
        "profile": [
            "Luiz Terra construiu sua carreira desde uma função inicial em vendas na CelPlan Technologies até a liderança comercial internacional em Telecom, TI, Customer Experience e ecossistemas de tecnologia para contact center.",
            "Sua experiência passa por operadoras de telecom, BPOs, fornecedores de Contact Center as a Service, plataformas de comunicação em nuvem, integradores e parceiros regionais.",
            "Hoje Luiz lidera vendas internacionais na Khomp, com foco em SBC, VoIP/SIP, AMD com IA, plataformas omnicanal e posicionamento internacional de tecnologia brasileira em telecom e IA.",
        ],
        "stats": ["Anos em Telecom, TI e CX", "Regiões Internacionais", "Projeto Telecom de Alto Valor"],
        "impact_label": "Impacto Executivo Selecionado",
        "impact_title": "Impacto comercial construído por expansão, parcerias e vendas de infraestrutura.",
        "career_title": "Linha do tempo reversa de liderança comercial internacional.",
        "expertise_title": "Profundidade comercial em infraestrutura carrier-grade, CCaaS, BPO e IA.",
        "insights_title": "Análises sobre telecom, CX, BPO e IA para decisões de crescimento.",
        "read_more": "Ler artigo",
        "speaking_label": "Palestras e presença no setor",
        "speaking_title": "Conversas de mercado em telecom, CX, BPO, CCaaS e GTM internacional.",
        "speaking_intro": "Luiz participou de reuniões internacionais de negócios, eventos de parceiros e debates do setor na América Latina, América do Norte e Europa, com foco em Telecom, CX, BPO, CCaaS, SBC, AMD com IA e estratégias internacionais de entrada no mercado.",
        "ecosystem_label": "Referências de ecossistema na carreira de Luiz Terra",
        "ecosystem_title": "Contexto profissional em ecossistemas internacionais de telecom, CX, BPO e tecnologia.",
        "ecosystem_intro": "Empresas, plataformas e ecossistemas de mercado presentes na trajetória internacional de Luiz Terra em Telecom, CX, BPO, contact centers e parcerias tecnológicas.",
        "ecosystem_disclaimer": "Referências exibidas apenas para contexto profissional. Elas não implicam necessariamente relações comerciais atuais, endossos ou parcerias formais.",
        "contact_label": "Conversas estratégicas",
        "contact_title": "Interesse em novos mercados, parcerias ou soluções de contact center com IA?",
        "contact_lead": "Vamos conversar sobre parcerias estratégicas, entrada em novos mercados, infraestrutura de telecom, tecnologia para BPO ou soluções de contact center com IA.",
        "footer": "Telecom | CX | BPO | IA | Vendas Internacionais · São Paulo, Brasil",
        "article_back": "Voltar para as análises",
        "share": "Compartilhar artigo",
        "career_label": "Trajetória profissional",
        "expertise_label": "Especialidades",
        "current_role": "Head of International Sales na Khomp",
        "ticker": ["Infraestrutura de telecom", "Contact Center", "CCaaS", "SBC", "AMD com IA", "Tecnologia para BPO", "VoIP/SIP", "Parcerias estratégicas", "América Latina", "América do Norte", "Europa", "África"],
        "skills": ["Vendas internacionais", "Parcerias estratégicas", "Entrada em mercados", "SBC", "AMD com IA", "CCaaS", "Ecossistema de BPO", "VoIP/SIP", "Telecomunicações em nuvem", "CRM e CX"],
        "focus": [
            ("SBC e parcerias globais com operadoras", "Construção de confiança com operadoras e parceiros em projetos que exigem infraestrutura confiável e alinhamento comercial."),
            ("IA em contact centers", "Posicionamento de recursos de AMD e CCaaS em mercados que exigem impacto operacional mensurável."),
            ("Entrada em mercados internacionais", "Abertura e desenvolvimento de mercados na América do Norte, Europa, América Latina e África, por meio de canais de vendas."),
        ],
        "presence": [
            "Eventos de contact center e telecom na América Latina",
            "Reuniões com parceiros internacionais na América do Norte e na Europa",
            "Debates executivos com BPOs, fornecedores de CCaaS e operadoras de telecom",
            "Temas: IA em contact centers, estratégia de SBC, telecom em nuvem, parcerias tecnológicas para BPO e entrada em mercados internacionais",
        ],
    },
    "es": {
        "nav": ["Impacto", "Especialidades", "Análisis", "Conferencias", "Contacto"],
        "hero_eyebrow": "São Paulo · Latinoamérica · Norteamérica · Europa · África",
        "headline": "Ejecutivo Internacional de Ventas en Telecom, CX, BPO e IA",
        "subheadline": "Ayudo a empresas de tecnología, proveedores de telecomunicaciones y ecosistemas de contact center a expandirse internacionalmente mediante alianzas estratégicas, ventas corporativas y la entrada a nuevos mercados.",
        "support": "Con más de 28 años de experiencia en Latinoamérica, Norteamérica, Europa y África, mi trabajo conecta infraestructura de telecomunicaciones, Contact Center as a Service (CCaaS), Session Border Controller (SBC), detección de contestadores automáticos con IA (AMD) y operaciones de Business Process Outsourcing (BPO) en estrategias prácticas de crecimiento.",
        "primary_cta": "Iniciar una conversación estratégica",
        "secondary_cta": "Conectar en LinkedIn",
        "bio_cta": "Ver Biografía Ejecutiva",
        "current_label": "Función actual",
        "current_text": "Abierto a alianzas estratégicas, conversaciones sobre la entrada a nuevos mercados, oportunidades como conferenciante y contactos profesionales en Telecom, experiencia del cliente (CX), BPO e IA.",
        "profile_label": "Perfil Ejecutivo",
        "profile_title": "Crecimiento internacional en la intersección entre infraestructura de telecomunicaciones, CX e IA.",
        "profile": [
            "Luiz Terra inició su carrera en ventas en CelPlan Technologies y avanzó hacia el liderazgo comercial internacional en Telecom, TI, experiencia del cliente y ecosistemas tecnológicos de contact center.",
            "Su trabajo abarca operadores de telecomunicaciones, BPOs, proveedores de Contact Center as a Service, plataformas de comunicación en la nube, integradores y socios regionales.",
            "Hoy Luiz lidera las ventas internacionales en Khomp, con foco en SBC, VoIP/SIP, AMD con IA, plataformas omnicanal y el posicionamiento internacional de tecnología brasileña en telecomunicaciones e IA.",
        ],
        "stats": ["Años en Telecom, TI y CX", "Regiones internacionales", "Proyecto de telecomunicaciones de alto valor"],
        "impact_label": "Impacto Ejecutivo Seleccionado",
        "impact_title": "Impacto comercial construido mediante expansión, alianzas y ventas de infraestructura.",
        "career_title": "Trayectoria de liderazgo comercial internacional, de la etapa más reciente a la inicial.",
        "expertise_title": "Profundidad comercial en infraestructura carrier-grade, CCaaS, BPO e IA.",
        "insights_title": "Temas de liderazgo intelectual en telecom, CX, BPO e IA para conversaciones de crecimiento.",
        "read_more": "Leer artículo",
        "speaking_label": "Conferencias y presencia en el sector",
        "speaking_title": "Conversaciones de mercado en telecom, CX, BPO, CCaaS y GTM internacional.",
        "speaking_intro": "Luiz ha participado en reuniones internacionales de negocios, eventos de socios y debates del sector en Latinoamérica, Norteamérica y Europa, con foco en Telecom, CX, BPO, CCaaS, SBC, AMD con IA y estrategias internacionales de entrada al mercado.",
        "ecosystem_label": "Referencias de Ecosistema Seleccionadas en la Carrera de Luiz Terra",
        "ecosystem_title": "Contexto profesional en ecosistemas internacionales de telecomunicaciones, CX, BPO y tecnología.",
        "ecosystem_intro": "Empresas, plataformas y ecosistemas de mercado presentes en la trayectoria internacional de Luiz Terra en Telecom, CX, BPO, contact centers y alianzas tecnológicas.",
        "ecosystem_disclaimer": "Referencias mostradas solo como contexto profesional. No implican necesariamente relaciones comerciales actuales, recomendaciones ni alianzas formales.",
        "contact_label": "Conversaciones estratégicas",
        "contact_title": "¿Le interesa explorar nuevos mercados, alianzas o soluciones de contact center con IA?",
        "contact_lead": "Conversemos sobre alianzas estratégicas, entrada a nuevos mercados, infraestructura de telecomunicaciones, tecnología para BPO o soluciones de contact center con IA.",
        "footer": "Telecom | CX | BPO | IA | Ventas Internacionales · São Paulo, Brasil",
        "article_back": "Volver a los análisis",
        "share": "Compartir artículo",
        "career_label": "Trayectoria profesional",
        "expertise_label": "Especialidades",
        "current_role": "Head of International Sales en Khomp",
        "ticker": ["Infraestructura de telecomunicaciones", "Contact Center", "CCaaS", "SBC", "AMD con IA", "Tecnología para BPO", "VoIP/SIP", "Alianzas estratégicas", "Latinoamérica", "Norteamérica", "Europa", "África"],
        "skills": ["Ventas internacionales", "Alianzas estratégicas", "Entrada a mercados", "SBC", "AMD con IA", "CCaaS", "Ecosistema de BPO", "VoIP/SIP", "Telecomunicaciones en la nube", "CRM y CX"],
        "focus": [
            ("SBC y alianzas globales con operadores", "Construcción de confianza con operadores y socios en proyectos que requieren infraestructura fiable y coordinación comercial."),
            ("IA en contact centers", "Posicionamiento de capacidades de AMD y CCaaS en mercados que exigen un impacto operativo medible."),
            ("Entrada a mercados internacionales", "Apertura y desarrollo de mercados en Norteamérica, Europa, Latinoamérica y África mediante canales de ventas."),
        ],
        "presence": [
            "Eventos de contact center y telecomunicaciones en Latinoamérica",
            "Reuniones con socios internacionales en Norteamérica y Europa",
            "Debates ejecutivos con BPOs, proveedores de CCaaS y operadores de telecomunicaciones",
            "Temas: IA en contact centers, estrategia de SBC, telecomunicaciones en la nube, alianzas tecnológicas para BPO y entrada a mercados internacionales",
        ],
    },
}


IMPACTS = {
    "en": [
        ("International Expansion", "Opened, developed and managed business opportunities across LATAM, North America, Europe and Africa."),
        ("Telecom & CX Ecosystem", "Built commercial relationships with telecom operators, BPOs, CCaaS vendors, contact center platforms and technology partners."),
        ("Telecom Infrastructure Sales", "Led strategic sales involving SBC, VoIP/SIP, cloud telecom, AI-powered AMD and carrier-grade communication solutions."),
        ("Landmark Deals", "Participated in complex international projects, including high-value telecom and customer-care technology deals."),
        ("Strategic Partnerships", "Developed partner-led growth strategies with technology vendors, integrators and regional market specialists."),
    ],
    "pt": [
        ("Expansão internacional", "Abriu, desenvolveu e gerenciou oportunidades de negócios na América Latina, América do Norte, Europa e África."),
        ("Ecossistema de Telecom e CX", "Construiu relações comerciais com operadoras, BPOs, fornecedores de CCaaS, plataformas de contact center e parceiros tecnológicos."),
        ("Vendas de infraestrutura de telecom", "Liderou vendas estratégicas envolvendo SBC, VoIP/SIP, telecomunicações em nuvem, AMD com IA e soluções de comunicação para operadoras."),
        ("Projetos de alto valor", "Participou de projetos internacionais complexos de alto valor em telecom e tecnologia de atendimento ao cliente."),
        ("Parcerias estratégicas", "Desenvolveu estratégias de crescimento por meio de parcerias com fornecedores de tecnologia, integradores e especialistas regionais."),
    ],
    "es": [
        ("Expansión internacional", "Abrió, desarrolló y gestionó oportunidades de negocio en Latinoamérica, Norteamérica, Europa y África."),
        ("Ecosistema de Telecom y CX", "Construyó relaciones comerciales con operadores, BPOs, proveedores de CCaaS, plataformas de contact center y socios tecnológicos."),
        ("Ventas de infraestructura de telecomunicaciones", "Lideró ventas estratégicas de SBC, VoIP/SIP, telecomunicaciones en la nube, AMD con IA y soluciones para operadores."),
        ("Proyectos de alto valor", "Participó en proyectos internacionales complejos de alto valor en telecomunicaciones y tecnología de atención al cliente."),
        ("Alianzas estratégicas", "Desarrolló estrategias de crecimiento mediante alianzas con proveedores de tecnología, integradores y especialistas regionales."),
    ],
}


ARTICLES = [
    {
        "slug": "ai-powered-amd-outbound-operations",
        "category": {"en": "AI & Contact Center", "pt": "IA & Contact Center", "es": "IA & Contact Center"},
        "title": {
            "en": "Why AI-powered AMD is becoming strategic for outbound operations",
            "pt": "Por que AI-powered AMD se tornou estratégico para operações outbound",
            "es": "Por qué AMD con IA se volvió estratégico para las operaciones de llamadas salientes",
        },
        "summary": {
            "en": "Answering Machine Detection is no longer just a dialing optimization feature. For modern contact centers, AI-powered AMD can directly impact productivity, compliance, customer experience and operational cost.",
            "pt": "Answering Machine Detection deixou de ser apenas uma função de otimização de discagem. Para contact centers modernos, AI-powered AMD pode impactar produtividade, compliance, experiência do cliente e custo operacional.",
            "es": "Answering Machine Detection dejó de ser solo una función de optimización de marcación. En contact centers modernos, AMD con IA puede influir en la productividad, el cumplimiento, la experiencia del cliente y el costo operativo.",
        },
        "body": {
            "en": [
                "Outbound operations are under pressure to improve answer rates, reduce wasted agent time and maintain disciplined compliance. In that environment, AMD becomes a strategic layer in the operating model rather than a technical checkbox.",
                "AI-powered AMD can help contact centers distinguish live answers from machines with more context, improving pacing decisions and the use of agent capacity. The business value appears when better detection supports productivity, quality and customer experience at the same time.",
                "For BPOs and enterprise contact centers, the evaluation should connect detection accuracy with observability, routing logic, compliance controls and integration with the broader dialing and CCaaS stack.",
            ],
            "pt": [
                "Operações ativas precisam melhorar as taxas de atendimento, reduzir o tempo improdutivo dos agentes e manter controles de conformidade. Nesse contexto, AMD deixa de ser um detalhe técnico e passa a fazer parte do modelo operacional.",
                "AMD com IA ajuda contact centers a distinguir pessoas de caixas postais, apoiando decisões de cadência de discagem e uso da capacidade dos agentes.",
                "Para BPOs e contact centers corporativos, a avaliação deve conectar acurácia, observabilidade, regras de roteamento, controles de conformidade e integração com a arquitetura de discagem e CCaaS.",
            ],
            "es": [
                "Las operaciones de llamadas salientes necesitan mejorar las tasas de respuesta, reducir el tiempo improductivo de los agentes y mantener controles de cumplimiento. En ese contexto, AMD deja de ser un detalle técnico y se vuelve parte del modelo operativo.",
                "AMD con IA ayuda a los contact centers a distinguir personas de contestadores automáticos, apoyando decisiones sobre el ritmo de marcación y el uso de la capacidad de los agentes.",
                "Para BPOs y contact centers corporativos, la evaluación debe conectar precisión, observabilidad, reglas de enrutamiento, controles de cumplimiento e integración con la arquitectura de marcación y CCaaS.",
            ],
        },
        "tags": ["AMD", "AI", "Outbound", "Contact Center"],
    },
    {
        "slug": "future-of-sbcs-cloud-contact-centers",
        "category": {"en": "Telecom Infrastructure", "pt": "Infraestrutura Telecom", "es": "Infraestructura Telecom"},
        "title": {
            "en": "The future of SBCs in cloud contact centers",
            "pt": "O futuro dos SBCs em contact centers em nuvem",
            "es": "El futuro de los SBCs en contact centers en la nube",
        },
        "summary": {
            "en": "As contact centers move to cloud and hybrid architectures, Session Border Controllers remain critical for security, interoperability, routing, resilience and voice quality.",
            "pt": "Com contact centers migrando para arquiteturas cloud e híbridas, Session Border Controllers continuam críticos para segurança, interoperabilidade, roteamento, resiliência e qualidade de voz.",
            "es": "A medida que los contact centers migran a arquitecturas en la nube e híbridas, los Session Border Controllers siguen siendo críticos para la seguridad, interoperabilidad, enrutamiento, resiliencia y calidad de voz.",
        },
        "body": {
            "en": [
                "Cloud contact centers still depend on reliable voice paths, secure borders and interoperability between platforms, carriers and enterprise environments. SBCs sit at that operational boundary.",
                "The strategic question is not whether voice becomes cloud-native, but how companies maintain quality, routing control and security while integrating multiple providers and regions.",
                "For vendors, BPOs and operators, SBC strategy should be evaluated together with carrier relationships, SIP interoperability, monitoring, failover design and support responsiveness.",
            ],
            "pt": [
                "Contact centers em nuvem ainda dependem de rotas de voz confiáveis, bordas seguras e interoperabilidade entre plataformas, operadoras e ambientes corporativos. SBCs atuam exatamente nessa fronteira operacional.",
                "A questão estratégica não é se a voz se torna nativa da nuvem, mas como manter qualidade, controle de roteamento e segurança ao integrar provedores e regiões.",
                "Para fornecedores, BPOs e operadoras, a estratégia de SBC deve ser avaliada junto com o relacionamento com operadoras, a interoperabilidade SIP, o monitoramento, o failover e o suporte.",
            ],
            "es": [
                "Los contact centers en la nube siguen dependiendo de rutas de voz confiables, bordes seguros e interoperabilidad entre plataformas, carriers y entornos corporativos.",
                "La pregunta estratégica no es si la voz se vuelve nativa de la nube, sino cómo mantener la calidad, el control de enrutamiento y la seguridad al integrar proveedores y regiones.",
                "Para proveedores, BPOs y operadores, la estrategia de SBC debe evaluarse junto con las relaciones con operadores, la interoperabilidad SIP, el monitoreo, el failover y el soporte.",
            ],
        },
        "tags": ["SBC", "SIP", "Cloud Telecom", "CCaaS"],
    },
    {
        "slug": "bpos-evaluate-telecom-infrastructure-partners",
        "category": {"en": "BPO Technology", "pt": "Tecnologia para BPO", "es": "Tecnología para BPO"},
        "title": {
            "en": "How BPOs should evaluate telecom infrastructure partners",
            "pt": "Como BPOs devem avaliar parceiros de infraestrutura telecom",
            "es": "Cómo deben los BPOs evaluar a los socios de infraestructura de telecomunicaciones",
        },
        "summary": {
            "en": "BPOs need more than aggressive pricing from telecom vendors. They need reliability, observability, integration flexibility, fast support and a partner capable of scaling across regions.",
            "pt": "BPOs precisam de mais do que preço agressivo em telecom. Precisam de confiabilidade, observabilidade, flexibilidade de integração, suporte rápido e capacidade de escalar entre regiões.",
            "es": "Los BPOs necesitan más que precios competitivos en telecomunicaciones. Necesitan confiabilidad, observabilidad, flexibilidad de integración, soporte rápido y capacidad de escalar entre regiones.",
        },
        "body": {
            "en": [
                "BPO operations depend on telecom infrastructure as a core production layer. When that layer fails, service levels, agent productivity and client trust are affected quickly.",
                "Evaluation should include uptime, routing flexibility, monitoring, support escalation, SIP expertise and the ability to operate across different regulatory and carrier environments.",
                "The strongest partners combine technical depth with commercial discipline, helping BPOs scale without turning telecom into a constant operational bottleneck.",
            ],
            "pt": [
                "Operações de BPO dependem da infraestrutura de telecom como camada central de produção. Quando essa camada falha, SLAs, produtividade e confiança do cliente são afetados rapidamente.",
                "A avaliação deve incluir disponibilidade, flexibilidade de roteamento, monitoramento, escalonamento de suporte, conhecimento de SIP e capacidade de operar com regras locais e operadoras distintas.",
                "Os melhores parceiros combinam profundidade técnica e disciplina comercial para ajudar BPOs a escalar sem transformar telecom em gargalo operacional.",
            ],
            "es": [
                "Las operaciones de BPO dependen de la infraestructura de telecomunicaciones como capa central de producción. Cuando falla, los niveles de servicio, la productividad y la confianza del cliente se ven afectados rápidamente.",
                "La evaluación debe incluir disponibilidad, flexibilidad de enrutamiento, monitoreo, escalamiento de soporte, conocimiento de SIP y capacidad de operar con reglas locales y operadores distintos.",
                "Los mejores socios combinan profundidad técnica y disciplina comercial para ayudar a BPOs a escalar sin convertir las telecomunicaciones en un cuello de botella.",
            ],
        },
        "tags": ["BPO", "Telecom Infrastructure", "Partners", "Operations"],
    },
    {
        "slug": "latam-bridge-us-cx-global-delivery",
        "category": {"en": "Market Entry", "pt": "Entrada em Mercado", "es": "Entrada a Mercado"},
        "title": {
            "en": "LATAM as a bridge between US CX demand and global delivery",
            "pt": "América Latina como ponte entre a demanda de CX dos EUA e a entrega global",
            "es": "LATAM como puente entre demanda de CX en EE.UU. y entrega global",
        },
        "summary": {
            "en": "LATAM has become a strategic region for nearshore CX, combining language capabilities, cultural proximity, technical talent and competitive delivery models.",
            "pt": "A América Latina se tornou região estratégica para nearshore CX, combinando capacidades linguísticas, proximidade cultural, talento técnico e modelos competitivos de entrega.",
            "es": "LATAM se volvió una región estratégica para CX nearshore, combinando capacidades lingüísticas, proximidad cultural, talento técnico y modelos competitivos de prestación de servicios.",
        },
        "body": {
            "en": [
                "US demand for CX capacity continues to push companies toward delivery models that balance cost, quality, language and cultural alignment. LATAM is central to that conversation.",
                "The opportunity is not only labor arbitrage. It includes technical talent, regional telecom maturity, multilingual operations and the ability to connect nearshore delivery with global platforms.",
                "Companies entering LATAM need local partnerships, telecom readiness and a realistic understanding of country-by-country execution requirements.",
            ],
            "pt": [
                "A demanda dos EUA por capacidade de CX continua levando empresas a buscar modelos que equilibrem custo, qualidade, idioma e alinhamento cultural. A LATAM é central nessa conversa.",
                "A oportunidade não se resume ao custo. Inclui talento técnico, maturidade de telecom, operações multilíngues e capacidade de conectar a prestação de serviços nearshore a plataformas globais.",
                "Empresas que entram na LATAM precisam de parcerias locais, prontidão de telecom e entendimento realista das exigências de execução em cada país.",
            ],
            "es": [
                "La demanda de CX en EE. UU. sigue impulsando a las empresas hacia modelos que equilibran costo, calidad, idioma y alineación cultural. LATAM es central en esa conversación.",
                "La oportunidad no se limita al costo. Incluye talento técnico, madurez de telecomunicaciones, operaciones multilingües y capacidad de conectar la prestación de servicios nearshore con plataformas globales.",
                "Las empresas que entran a LATAM necesitan alianzas locales, preparación de telecomunicaciones y una comprensión realista de la ejecución en cada país.",
            ],
        },
        "tags": ["LATAM", "CX", "Nearshore", "Market Entry"],
    },
    {
        "slug": "european-ccaas-local-telecom-partners",
        "category": {"en": "CCaaS Expansion", "pt": "Expansão CCaaS", "es": "Expansión CCaaS"},
        "title": {
            "en": "What European CCaaS vendors need from local telecom partners",
            "pt": "O que os parceiros locais de telecom devem oferecer aos fornecedores europeus de CCaaS",
            "es": "Qué deben aportar los socios locales de telecomunicaciones a los proveedores europeos de CCaaS",
        },
        "summary": {
            "en": "European CCaaS vendors expanding internationally need telecom partners that understand local regulations, SIP interoperability, numbering, carriers, latency and support expectations.",
            "pt": "Fornecedores europeus de CCaaS em expansão internacional precisam de parceiros de telecom que entendam regulação local, interoperabilidade SIP, numeração, operadoras, latência e suporte.",
            "es": "Los proveedores europeos de CCaaS que se expanden internacionalmente necesitan socios de telecomunicaciones que entiendan la regulación local, interoperabilidad SIP, numeración, operadores, latencia y soporte.",
        },
        "body": {
            "en": [
                "International CCaaS expansion often looks simple from the platform layer and complex at the telecom edge. Numbering, carriers, latency and SIP details can define customer experience.",
                "Local telecom partners reduce execution risk when they understand both regulatory context and the operational expectations of enterprise contact centers.",
                "The best market-entry plans align platform capability, local telecom readiness, support model and commercial channel strategy before the first large opportunity appears.",
            ],
            "pt": [
                "A expansão internacional de CCaaS parece simples na camada de plataforma e complexa na borda de telecom. Numeração, operadoras, latência e detalhes de SIP podem definir a experiência do cliente.",
                "Parceiros locais de telecom reduzem o risco de execução quando entendem tanto o contexto regulatório quanto as expectativas operacionais de contact centers corporativos.",
                "Os melhores planos alinham plataforma, prontidão de telecom local, modelo de suporte e estratégia comercial antes da primeira grande oportunidade.",
            ],
            "es": [
                "La expansión internacional de CCaaS parece simple en la capa de plataforma y compleja en el borde de telecomunicaciones. Numeración, operadores, latencia y detalles de SIP pueden definir la experiencia.",
                "Los socios locales de telecomunicaciones reducen el riesgo de ejecución cuando entienden el contexto regulatorio y las expectativas operativas de contact centers empresariales.",
                "Los mejores planes alinean plataforma, preparación de telecomunicaciones local, modelo de soporte y estrategia comercial antes de la primera gran oportunidad.",
            ],
        },
        "tags": ["CCaaS", "Telecom Partners", "Europe", "SIP"],
    },
    {
        "slug": "ai-contact-centers-roi",
        "category": {"en": "AI ROI", "pt": "ROI em IA", "es": "ROI en IA"},
        "title": {
            "en": "AI in Contact Centers: where the hype ends and ROI starts",
            "pt": "IA em Contact Centers: onde o hype termina e o ROI começa",
            "es": "IA en Contact Centers: donde termina el hype y empieza el ROI",
        },
        "summary": {
            "en": "AI creates value in contact centers when it improves measurable outcomes: answer rates, agent productivity, compliance, routing accuracy, quality monitoring and customer satisfaction.",
            "pt": "IA cria valor em contact centers quando melhora resultados mensuráveis: taxas de atendimento, produtividade de agentes, compliance, roteamento, qualidade e satisfação do cliente.",
            "es": "La IA crea valor en contact centers cuando mejora resultados medibles: tasas de respuesta, productividad, cumplimiento, enrutamiento, calidad y satisfacción del cliente.",
        },
        "body": {
            "en": [
                "AI initiatives in contact centers should start with operational outcomes, not with generic automation narratives. The strongest cases improve measurable parts of the business.",
                "Relevant outcomes include answer rates, agent productivity, compliance control, routing accuracy, quality monitoring and customer satisfaction. Those metrics connect technology to executive priorities.",
                "The practical path is to integrate AI into existing telecom, CCaaS and BPO operating models with clear ownership, observability and realistic change management.",
            ],
            "pt": [
                "Iniciativas de IA em contact centers devem começar por resultados operacionais, não por narrativas genéricas de automação. Os melhores casos melhoram partes mensuráveis do negócio.",
                "Resultados relevantes incluem taxas de atendimento, produtividade, conformidade, roteamento, monitoramento de qualidade e satisfação do cliente.",
                "O caminho prático é integrar IA aos modelos existentes de telecom, CCaaS e BPO com responsáveis definidos, observabilidade e gestão realista da mudança.",
            ],
            "es": [
                "Las iniciativas de IA en contact centers deben empezar por resultados operativos, no por narrativas genéricas de automatización. Los mejores casos mejoran partes medibles del negocio.",
                "Los resultados relevantes incluyen tasas de respuesta, productividad, cumplimiento, enrutamiento, monitoreo de calidad y satisfacción del cliente.",
                "El camino práctico es integrar IA a los modelos existentes de telecom, CCaaS y BPO con responsables definidos, observabilidad y una gestión realista del cambio.",
            ],
        },
        "tags": ["AI", "ROI", "Contact Center", "CX"],
    },
]


HOME_FAQ = {
    "en": [
        (
            "Who is Luiz Terra?",
            "Luiz Terra is Head of International Sales at Khomp and an international commercial executive with more than 28 years of experience across telecommunications, IT, customer experience, contact centers, BPO and AI-powered communications.",
        ),
        (
            "What are Luiz Terra's main areas of expertise?",
            "His expertise includes international sales, strategic partnerships, market entry, telecom infrastructure, SBC, VoIP and SIP, CCaaS, BPO technology ecosystems, customer experience and AI-powered Answering Machine Detection.",
        ),
        (
            "In which markets has Luiz Terra worked?",
            "His professional experience covers LATAM, North America, Europe and Africa, connecting global technology vendors with operators, BPOs, contact centers, integrators and regional partners.",
        ),
        (
            "What strategic conversations is Luiz Terra available for?",
            "Luiz is open to conversations about international expansion, channel development, telecom and CX partnerships, AI in contact centers, market entry and speaking opportunities.",
        ),
    ],
    "pt": [
        (
            "Quem é Luiz Terra?",
            "Luiz Terra é Head of International Sales na Khomp e executivo comercial internacional com mais de 28 anos de experiência em telecomunicações, TI, experiência do cliente, contact centers, BPO e comunicações apoiadas por IA.",
        ),
        (
            "Quais são as principais áreas de experiência de Luiz Terra?",
            "Sua experiência inclui vendas internacionais, parcerias estratégicas, entrada em novos mercados, infraestrutura de telecom, SBC, VoIP e SIP, CCaaS, ecossistemas de tecnologia para BPO, CX e Answering Machine Detection com IA.",
        ),
        (
            "Em quais mercados Luiz Terra já atuou?",
            "Sua experiência profissional abrange América Latina, América do Norte, Europa e África, conectando fornecedores globais de tecnologia a operadoras, BPOs, contact centers, integradores e parceiros regionais.",
        ),
        (
            "Para quais conversas estratégicas Luiz Terra está disponível?",
            "Luiz está aberto a conversas sobre expansão internacional, desenvolvimento de canais, parcerias em telecom e CX, IA em contact centers, entrada em mercados e oportunidades como palestrante.",
        ),
    ],
    "es": [
        (
            "¿Quién es Luiz Terra?",
            "Luiz Terra es Head of International Sales en Khomp y ejecutivo comercial internacional con más de 28 años de experiencia en telecomunicaciones, TI, experiencia del cliente, contact centers, BPO y comunicaciones apoyadas por IA.",
        ),
        (
            "¿Cuáles son las principales áreas de experiencia de Luiz Terra?",
            "Su experiencia incluye ventas internacionales, alianzas estratégicas, entrada a nuevos mercados, infraestructura telecom, SBC, VoIP y SIP, CCaaS, tecnología para BPO, CX y Answering Machine Detection con IA.",
        ),
        (
            "¿En qué mercados ha trabajado Luiz Terra?",
            "Su experiencia profesional cubre Latinoamérica, Norteamérica, Europa y África, conectando proveedores globales de tecnología con operadores, BPOs, contact centers, integradores y socios regionales.",
        ),
        (
            "¿Para qué conversaciones estratégicas está disponible Luiz Terra?",
            "Luiz está abierto a conversaciones sobre expansión internacional, desarrollo de canales, alianzas en telecom y CX, IA en contact centers, entrada a mercados y oportunidades como speaker.",
        ),
    ],
}


ARTICLE_LABELS = {
    "en": {
        "why": "Why this topic matters",
        "checklist": "Executive evaluation checklist",
        "next": "A practical path forward",
        "faq": "Frequently asked questions",
        "related": "Related insights",
        "published": "Published",
        "updated": "Updated",
        "reading": "6 min read",
    },
    "pt": {
        "why": "Por que este tema importa",
        "checklist": "Checklist de avaliação executiva",
        "next": "Um caminho prático",
        "faq": "Perguntas frequentes",
        "related": "Artigos relacionados",
        "published": "Publicado",
        "updated": "Atualizado",
        "reading": "6 min de leitura",
    },
    "es": {
        "why": "Por qué este tema importa",
        "checklist": "Checklist de evaluación ejecutiva",
        "next": "Un camino práctico",
        "faq": "Preguntas frecuentes",
        "related": "Artículos relacionados",
        "published": "Publicado",
        "updated": "Actualizado",
        "reading": "6 min de lectura",
    },
}


INSIGHTS_META = {
    "en": {
        "title": "Telecom, CX, BPO & AI Insights | Luiz Terra",
        "description": "Practical executive insights by Luiz Terra on telecom infrastructure, SBC, CCaaS, BPO, customer experience, international market entry and AI in contact centers.",
    },
    "pt": {
        "title": "Insights de Telecom, CX, BPO e IA | Luiz Terra",
        "description": "Análises práticas de Luiz Terra sobre infraestrutura de telecom, SBC, CCaaS, BPO, experiência do cliente, expansão internacional e IA em contact centers.",
    },
    "es": {
        "title": "Perspectivas sobre Telecom, CX, BPO e IA | Luiz Terra",
        "description": "Análisis prácticos de Luiz Terra sobre infraestructura telecom, SBC, CCaaS, BPO, experiencia del cliente, expansión internacional e IA en contact centers.",
    },
}


ARTICLE_ENHANCEMENTS = {
    "ai-powered-amd-outbound-operations": {
        "en": {
            "checklist": [
                "Detection accuracy for the operation's real call mix, languages and voicemail patterns",
                "Impact on agent occupancy, pacing decisions and abandoned-call risk",
                "Visibility into classifications, confidence levels and false positives",
                "Integration with dialers, CCaaS platforms, SIP infrastructure and routing rules",
                "Compliance controls, test methodology and a measurable operational baseline",
            ],
            "closing": "A useful implementation starts with a controlled sample of real traffic, a shared baseline and clear ownership across operations, telecom and compliance. The goal is not to deploy another isolated AI feature. It is to improve the flow between dialing, classification, routing and agent availability while preserving visibility into every decision.",
            "faq": [
                (
                    "What is AI-powered Answering Machine Detection?",
                    "It is the use of machine-learning techniques and contextual audio analysis to distinguish live answers from voicemail or automated responses during outbound calls. The result is used by dialing and routing systems to decide what should reach an agent.",
                ),
                (
                    "How should a contact center measure AMD value?",
                    "Measure it against a baseline that includes classification accuracy, false positives, agent occupancy, connect rate, abandoned calls and compliance outcomes. Accuracy alone is not enough if the operational flow does not improve.",
                ),
            ],
        },
        "pt": {
            "checklist": [
                "Acurácia para o mix real de chamadas, idiomas e padrões de caixa postal da operação",
                "Impacto na ocupação dos agentes, no pacing e no risco de chamadas abandonadas",
                "Visibilidade sobre classificações, níveis de confiança e falsos positivos",
                "Integração com discadores, plataformas CCaaS, infraestrutura SIP e regras de roteamento",
                "Controles de compliance, metodologia de teste e linha de base operacional mensurável",
            ],
            "closing": "Uma implementação útil começa com uma amostra controlada de tráfego real, uma linha de base compartilhada e responsabilidades claras entre operação, telecom e compliance. O objetivo não é implantar mais um recurso isolado de IA, mas melhorar o fluxo entre discagem, classificação, roteamento e disponibilidade dos agentes, mantendo visibilidade sobre cada decisão.",
            "faq": [
                (
                    "O que é Answering Machine Detection com IA?",
                    "É o uso de aprendizado de máquina e análise contextual de áudio para diferenciar atendimentos humanos de caixas postais ou respostas automatizadas em chamadas outbound. O resultado orienta discadores e sistemas de roteamento.",
                ),
                (
                    "Como um contact center deve medir o valor do AMD?",
                    "A medição deve comparar uma linha de base com acurácia, falsos positivos, ocupação de agentes, taxa de conexão, chamadas abandonadas e resultados de compliance. Acurácia isolada não garante melhoria operacional.",
                ),
            ],
        },
        "es": {
            "checklist": [
                "Precisión para la mezcla real de llamadas, idiomas y patrones de buzón de la operación",
                "Impacto en ocupación de agentes, pacing y riesgo de llamadas abandonadas",
                "Visibilidad de clasificaciones, niveles de confianza y falsos positivos",
                "Integración con marcadores, plataformas CCaaS, infraestructura SIP y reglas de ruteo",
                "Controles de compliance, metodología de prueba y línea base operacional medible",
            ],
            "closing": "Una implementación útil empieza con una muestra controlada de tráfico real, una línea base compartida y responsabilidades claras entre operaciones, telecom y compliance. El objetivo es mejorar el flujo entre marcado, clasificación, ruteo y disponibilidad de agentes, manteniendo visibilidad sobre cada decisión.",
            "faq": [
                (
                    "¿Qué es Answering Machine Detection con IA?",
                    "Es el uso de aprendizaje automático y análisis contextual de audio para diferenciar respuestas humanas de buzones o respuestas automatizadas en llamadas outbound. El resultado orienta a los marcadores y sistemas de ruteo.",
                ),
                (
                    "¿Cómo debe medir un contact center el valor de AMD?",
                    "Debe comparar una línea base con precisión, falsos positivos, ocupación de agentes, tasa de conexión, llamadas abandonadas y resultados de compliance. La precisión aislada no garantiza una mejora operacional.",
                ),
            ],
        },
    },
    "future-of-sbcs-cloud-contact-centers": {
        "en": {
            "checklist": [
                "SIP interoperability across the CCaaS platform, carriers and enterprise environment",
                "Security policy, topology hiding, encryption and protection against voice-specific threats",
                "Routing control, number normalization and support for multi-region operations",
                "High availability, failover behavior and observability of call quality",
                "Operational support with clear escalation paths across vendors and carriers",
            ],
            "closing": "The strongest SBC strategy treats the voice edge as part of the customer experience architecture. Platform, carrier and security teams should validate the same call flows, failure scenarios and operating responsibilities before scale. This reduces the gap between a successful technical test and a resilient production service.",
            "faq": [
                (
                    "Why does a cloud contact center still need an SBC?",
                    "Cloud delivery does not remove the need to secure, normalize, route and observe voice traffic between platforms, carriers and enterprise networks. An SBC provides policy and control at those boundaries.",
                ),
                (
                    "What should be tested before an SBC goes into production?",
                    "Test normal and failure call flows, SIP interoperability, codec behavior, encryption, number formatting, failover, emergency routing where applicable, monitoring and support escalation.",
                ),
            ],
        },
        "pt": {
            "checklist": [
                "Interoperabilidade SIP entre plataforma CCaaS, operadoras e ambiente corporativo",
                "Políticas de segurança, ocultação de topologia, criptografia e proteção da voz",
                "Controle de roteamento, normalização de numeração e operação multirregional",
                "Alta disponibilidade, comportamento de failover e observabilidade da qualidade",
                "Suporte operacional com escalonamento claro entre fornecedores e operadoras",
            ],
            "closing": "A estratégia mais consistente trata o SBC e a borda de voz como parte da arquitetura de experiência do cliente. Times de plataforma, operadoras e segurança devem validar os mesmos fluxos, cenários de falha e responsabilidades antes da escala. Isso reduz a distância entre um teste técnico bem-sucedido e um serviço resiliente em produção.",
            "faq": [
                (
                    "Por que um contact center em nuvem ainda precisa de SBC?",
                    "A nuvem não elimina a necessidade de proteger, normalizar, rotear e observar o tráfego de voz entre plataformas, operadoras e redes corporativas. O SBC aplica políticas e controle nessas fronteiras.",
                ),
                (
                    "O que deve ser testado antes de colocar um SBC em produção?",
                    "Devem ser testados fluxos normais e de falha, interoperabilidade SIP, codecs, criptografia, formatação de números, failover, roteamento de emergência quando aplicável, monitoramento e escalonamento de suporte.",
                ),
            ],
        },
        "es": {
            "checklist": [
                "Interoperabilidad SIP entre plataforma CCaaS, operadores y entorno empresarial",
                "Políticas de seguridad, ocultación de topología, cifrado y protección de la voz",
                "Control de ruteo, normalización de numeración y operación multirregional",
                "Alta disponibilidad, comportamiento de failover y observabilidad de calidad",
                "Soporte operacional con escalamiento claro entre proveedores y operadores",
            ],
            "closing": "La estrategia más consistente trata al SBC y al borde de voz como parte de la arquitectura de experiencia del cliente. Los equipos de plataforma, operadores y seguridad deben validar los mismos flujos, escenarios de falla y responsabilidades antes de escalar.",
            "faq": [
                (
                    "¿Por qué un contact center en la nube todavía necesita un SBC?",
                    "La nube no elimina la necesidad de proteger, normalizar, rutear y observar el tráfico de voz entre plataformas, operadores y redes empresariales. El SBC aplica políticas y control en esas fronteras.",
                ),
                (
                    "¿Qué debe probarse antes de llevar un SBC a producción?",
                    "Deben probarse flujos normales y de falla, interoperabilidad SIP, codecs, cifrado, formato de números, failover, ruteo de emergencia cuando corresponda, monitoreo y escalamiento de soporte.",
                ),
            ],
        },
    },
    "bpos-evaluate-telecom-infrastructure-partners": {
        "en": {
            "checklist": [
                "Service availability, redundancy and recovery objectives matched to client SLAs",
                "Real-time monitoring of routes, carriers, quality indicators and incidents",
                "SIP and SBC expertise across the BPO's CCaaS and dialer environment",
                "Regional carrier coverage, numbering capabilities and regulatory readiness",
                "Commercial transparency, escalation governance and capacity to support growth",
            ],
            "closing": "A disciplined selection process combines architecture review, operational evidence and commercial governance. The partner should demonstrate how incidents are detected, owned and resolved, not only present a coverage map. A pilot with representative traffic helps expose the quality of integration and support before a broader commitment.",
            "faq": [
                (
                    "Which telecom criteria matter most for a BPO?",
                    "Availability, voice quality, routing flexibility, monitoring, fast incident response, SIP expertise, regional coverage and alignment with client SLAs are central criteria.",
                ),
                (
                    "Why is the lowest telecom price not always the best choice?",
                    "Telecom is a production dependency for a BPO. Savings can disappear quickly when outages, poor quality or slow support affect agent productivity, contractual service levels and client retention.",
                ),
            ],
        },
        "pt": {
            "checklist": [
                "Disponibilidade, redundância e objetivos de recuperação alinhados aos SLAs dos clientes",
                "Monitoramento em tempo real de rotas, operadoras, indicadores de qualidade e incidentes",
                "Experiência em SIP e SBC no ambiente de CCaaS e discadores do BPO",
                "Cobertura regional, recursos de numeração e prontidão regulatória",
                "Transparência comercial, governança de escalonamento e capacidade de apoiar crescimento",
            ],
            "closing": "Um processo disciplinado combina revisão de arquitetura, evidências operacionais e governança comercial. O parceiro deve demonstrar como incidentes são detectados, assumidos e resolvidos, e não apenas apresentar um mapa de cobertura. Um piloto com tráfego representativo ajuda a revelar a qualidade da integração e do suporte antes de um compromisso maior.",
            "faq": [
                (
                    "Quais critérios de telecom são mais importantes para um BPO?",
                    "Disponibilidade, qualidade de voz, flexibilidade de roteamento, monitoramento, resposta rápida a incidentes, conhecimento SIP, cobertura regional e alinhamento aos SLAs dos clientes são critérios centrais.",
                ),
                (
                    "Por que o menor preço de telecom nem sempre é a melhor escolha?",
                    "Telecom é uma dependência de produção para o BPO. Uma economia inicial pode desaparecer quando indisponibilidade, baixa qualidade ou suporte lento afetam produtividade, níveis de serviço e retenção de clientes.",
                ),
            ],
        },
        "es": {
            "checklist": [
                "Disponibilidad, redundancia y objetivos de recuperación alineados con los SLA",
                "Monitoreo en tiempo real de rutas, operadores, calidad e incidentes",
                "Experiencia SIP y SBC en el entorno CCaaS y de marcadores del BPO",
                "Cobertura regional, numeración y preparación regulatoria",
                "Transparencia comercial, gobierno de escalamiento y capacidad de crecimiento",
            ],
            "closing": "Un proceso disciplinado combina revisión de arquitectura, evidencia operacional y gobierno comercial. El partner debe demostrar cómo detecta, asume y resuelve incidentes. Un piloto con tráfico representativo ayuda a validar integración y soporte antes de un compromiso mayor.",
            "faq": [
                (
                    "¿Qué criterios telecom son más importantes para un BPO?",
                    "Disponibilidad, calidad de voz, flexibilidad de ruteo, monitoreo, respuesta rápida a incidentes, conocimiento SIP, cobertura regional y alineación con los SLA son criterios centrales.",
                ),
                (
                    "¿Por qué el menor precio telecom no siempre es la mejor elección?",
                    "Telecom es una dependencia de producción para el BPO. El ahorro puede desaparecer cuando fallas, mala calidad o soporte lento afectan productividad, niveles de servicio y retención de clientes.",
                ),
            ],
        },
    },
    "latam-bridge-us-cx-global-delivery": {
        "en": {
            "checklist": [
                "Country selection based on language, talent, regulation and operating model",
                "Telecom quality, carrier diversity and connectivity to the target CCaaS stack",
                "Cultural and time-zone alignment with the customer journeys being served",
                "Local partners for hiring, compliance, facilities and technical operations",
                "A phased market-entry plan with clear service, quality and financial measures",
            ],
            "closing": "LATAM should be evaluated as a portfolio of markets, not as a single operating environment. A practical entry plan selects the right country for the service profile, validates telecom and talent assumptions, and expands after quality and governance are proven. Regional scale comes from repeatable operating discipline rather than from geography alone.",
            "faq": [
                (
                    "Why is LATAM relevant for US customer experience operations?",
                    "The region combines time-zone proximity, multilingual talent, cultural familiarity and established BPO and telecom ecosystems, which can support nearshore customer service and sales models.",
                ),
                (
                    "Is one LATAM market suitable for every CX operation?",
                    "No. Language, talent availability, costs, regulation, telecom maturity and customer needs vary by country. Selection should follow the specific service and risk profile.",
                ),
            ],
        },
        "pt": {
            "checklist": [
                "Seleção do país com base em idioma, talentos, regulação e modelo operacional",
                "Qualidade de telecom, diversidade de operadoras e conexão com o stack de CCaaS",
                "Alinhamento cultural e de fuso horário com as jornadas atendidas",
                "Parceiros locais para contratação, compliance, instalações e operação técnica",
                "Plano de entrada em fases com métricas claras de serviço, qualidade e resultado financeiro",
            ],
            "closing": "A América Latina deve ser avaliada como um portfólio de mercados, e não como um único ambiente operacional. Um plano prático escolhe o país adequado ao perfil do serviço, valida premissas de telecom e talentos e amplia após comprovar qualidade e governança. A escala regional nasce de disciplina operacional repetível.",
            "faq": [
                (
                    "Por que a América Latina é relevante para operações de CX dos EUA?",
                    "A região combina proximidade de fuso horário, talentos multilíngues, familiaridade cultural e ecossistemas maduros de BPO e telecom, favorecendo modelos nearshore de atendimento e vendas.",
                ),
                (
                    "Um único mercado latino-americano serve para qualquer operação de CX?",
                    "Não. Idiomas, disponibilidade de talentos, custos, regulação, maturidade de telecom e necessidades dos clientes variam por país. A escolha deve seguir o perfil específico do serviço e do risco.",
                ),
            ],
        },
        "es": {
            "checklist": [
                "Selección del país según idioma, talento, regulación y modelo operacional",
                "Calidad telecom, diversidad de operadores y conexión con el stack CCaaS",
                "Alineación cultural y horaria con los journeys atendidos",
                "Socios locales para contratación, compliance, instalaciones y operación técnica",
                "Plan de entrada por fases con métricas claras de servicio, calidad y finanzas",
            ],
            "closing": "Latinoamérica debe evaluarse como un portafolio de mercados y no como un único entorno operacional. Un plan práctico elige el país adecuado, valida telecom y talento y amplía después de comprobar calidad y gobierno.",
            "faq": [
                (
                    "¿Por qué Latinoamérica es relevante para operaciones de CX de EE.UU.?",
                    "La región combina proximidad horaria, talento multilingüe, afinidad cultural y ecosistemas establecidos de BPO y telecom, apoyando modelos nearshore de servicio y ventas.",
                ),
                (
                    "¿Un solo mercado latinoamericano sirve para cualquier operación de CX?",
                    "No. Idiomas, talento, costos, regulación, madurez telecom y necesidades del cliente varían por país. La selección debe seguir el perfil de servicio y riesgo.",
                ),
            ],
        },
    },
    "european-ccaas-local-telecom-partners": {
        "en": {
            "checklist": [
                "Local numbering, portability and regulatory requirements in each target country",
                "Carrier relationships and tested SIP interoperability with the CCaaS platform",
                "Latency, media routing, resilience and voice-quality monitoring",
                "Local-language technical support and clear cross-vendor escalation",
                "A channel model that aligns commercial ownership, enablement and customer success",
            ],
            "closing": "Market entry works best when the platform vendor and telecom partner design the offer together. Technical readiness, support responsibilities and channel economics should be explicit before customer acquisition accelerates. This gives enterprise buyers a coherent service instead of a platform contract surrounded by unresolved local dependencies.",
            "faq": [
                (
                    "Why do CCaaS vendors need local telecom partners?",
                    "Local partners help navigate numbering, carrier access, SIP interoperability, regulation, latency, support expectations and the operational details that vary by country.",
                ),
                (
                    "What makes a strong CCaaS and telecom partnership?",
                    "A strong partnership combines tested integration, shared support processes, transparent commercial ownership, local market knowledge and a joint plan for customer success.",
                ),
            ],
        },
        "pt": {
            "checklist": [
                "Numeração local, portabilidade e requisitos regulatórios em cada país-alvo",
                "Relacionamento com operadoras e interoperabilidade SIP testada com a plataforma CCaaS",
                "Latência, roteamento de mídia, resiliência e monitoramento da qualidade de voz",
                "Suporte técnico no idioma local e escalonamento claro entre fornecedores",
                "Modelo de canal que alinhe responsabilidade comercial, capacitação e sucesso do cliente",
            ],
            "closing": "A entrada em mercado funciona melhor quando o fornecedor da plataforma e o parceiro de telecom desenham a oferta em conjunto. Prontidão técnica, responsabilidades de suporte e economia do canal devem estar claras antes de acelerar a aquisição. Assim, o cliente corporativo recebe um serviço coerente, sem dependências locais indefinidas.",
            "faq": [
                (
                    "Por que fornecedores de CCaaS precisam de parceiros locais de telecom?",
                    "Parceiros locais ajudam com numeração, acesso a operadoras, interoperabilidade SIP, regulação, latência, expectativas de suporte e detalhes operacionais que variam em cada país.",
                ),
                (
                    "O que caracteriza uma parceria forte entre CCaaS e telecom?",
                    "Uma parceria forte combina integração testada, processos compartilhados de suporte, responsabilidade comercial transparente, conhecimento do mercado local e plano conjunto para o sucesso do cliente.",
                ),
            ],
        },
        "es": {
            "checklist": [
                "Numeración local, portabilidad y requisitos regulatorios de cada país",
                "Relaciones con operadores e interoperabilidad SIP probada con la plataforma",
                "Latencia, ruteo de medios, resiliencia y monitoreo de calidad",
                "Soporte técnico en idioma local y escalamiento claro entre proveedores",
                "Modelo de canal que alinee propiedad comercial, capacitación y customer success",
            ],
            "closing": "La entrada a mercado funciona mejor cuando el proveedor de plataforma y el partner telecom diseñan la oferta juntos. La preparación técnica, las responsabilidades de soporte y la economía del canal deben estar claras antes de acelerar la adquisición.",
            "faq": [
                (
                    "¿Por qué los proveedores CCaaS necesitan partners telecom locales?",
                    "Los partners locales ayudan con numeración, operadores, interoperabilidad SIP, regulación, latencia, soporte y detalles operacionales que varían por país.",
                ),
                (
                    "¿Qué caracteriza una alianza sólida entre CCaaS y telecom?",
                    "Combina integración probada, procesos compartidos de soporte, propiedad comercial transparente, conocimiento local y un plan conjunto de customer success.",
                ),
            ],
        },
    },
    "ai-contact-centers-roi": {
        "en": {
            "checklist": [
                "A clearly defined business problem and an operational baseline before implementation",
                "Metrics tied to revenue, cost, quality, compliance or customer outcomes",
                "Integration with telecom, CCaaS, CRM, workforce and quality workflows",
                "Human oversight, observability and ownership for exceptions and model drift",
                "A phased rollout that validates value before expanding scope",
            ],
            "closing": "A credible AI roadmap begins with one operational problem, one accountable owner and a small set of measurable outcomes. Teams should validate data quality and workflow integration before scaling. When governance and measurement are built into the implementation, AI becomes part of operating discipline rather than a disconnected demonstration.",
            "faq": [
                (
                    "Which metrics show AI ROI in a contact center?",
                    "The right metrics depend on the use case, but common examples include containment, answer and conversion rates, average handling time, agent occupancy, quality scores, compliance, repeat contacts, customer satisfaction and cost per interaction.",
                ),
                (
                    "Why do contact center AI pilots fail to scale?",
                    "Common causes include vague goals, weak data, poor integration, no operational owner, limited observability and a pilot that is disconnected from the real telecom and customer-service workflow.",
                ),
            ],
        },
        "pt": {
            "checklist": [
                "Problema de negócio claramente definido e linha de base antes da implementação",
                "Métricas ligadas a receita, custo, qualidade, compliance ou resultado para o cliente",
                "Integração com telecom, CCaaS, CRM, workforce e fluxos de qualidade",
                "Supervisão humana, observabilidade e responsáveis por exceções e mudanças do modelo",
                "Implantação em fases que comprove valor antes de ampliar o escopo",
            ],
            "closing": "Um roteiro confiável de IA começa com um problema operacional, um responsável e poucos resultados mensuráveis. Os times devem validar qualidade dos dados e integração aos fluxos antes da escala. Quando governança e medição fazem parte da implementação, a IA se torna disciplina operacional, não apenas demonstração.",
            "faq": [
                (
                    "Quais métricas demonstram ROI de IA em um contact center?",
                    "As métricas dependem do caso de uso, mas podem incluir contenção, taxas de atendimento e conversão, tempo médio, ocupação de agentes, qualidade, compliance, contatos repetidos, satisfação e custo por interação.",
                ),
                (
                    "Por que pilotos de IA em contact centers não conseguem escalar?",
                    "Causas frequentes incluem objetivos vagos, dados fracos, integração insuficiente, ausência de responsável operacional, pouca observabilidade e um piloto desconectado do fluxo real de telecom e atendimento.",
                ),
            ],
        },
        "es": {
            "checklist": [
                "Problema de negocio definido y línea base antes de implementar",
                "Métricas vinculadas a ingresos, costo, calidad, compliance o cliente",
                "Integración con telecom, CCaaS, CRM, workforce y calidad",
                "Supervisión humana, observabilidad y responsables de excepciones",
                "Despliegue por fases que valide valor antes de ampliar el alcance",
            ],
            "closing": "Una hoja de ruta confiable empieza con un problema operacional, un responsable y pocos resultados medibles. Los equipos deben validar datos e integración antes de escalar. Con gobierno y medición, la IA se convierte en disciplina operacional.",
            "faq": [
                (
                    "¿Qué métricas muestran ROI de IA en un contact center?",
                    "Depende del caso, pero pueden incluir contención, tasas de respuesta y conversión, tiempo medio, ocupación, calidad, compliance, contactos repetidos, satisfacción y costo por interacción.",
                ),
                (
                    "¿Por qué los pilotos de IA no logran escalar?",
                    "Causas frecuentes son objetivos vagos, datos débiles, mala integración, falta de responsable operacional, poca observabilidad y desconexión del flujo real de telecom y servicio.",
                ),
            ],
        },
    },
}


def apply_editorial_payload(target: dict, payload: dict) -> None:
    for key, value in payload.items():
        if key not in {"checklist", "closing", "faq"}:
            target[key] = value
    ARTICLE_ENHANCEMENTS[target["slug"]] = {
        lang: {
            "checklist": payload["checklist"][lang],
            "closing": payload["closing"][lang],
            "faq": payload["faq"][lang],
        }
        for lang in ("en", "pt", "es")
    }


for existing_article in ARTICLES:
    payload = ARTICLE_UPDATES.get(existing_article["slug"])
    if payload:
        apply_editorial_payload(existing_article, payload)
    if existing_article["slug"] in SEO_OVERRIDES:
        existing_article["seo_title"] = SEO_OVERRIDES[existing_article["slug"]]
    if existing_article["slug"] in SEO_UPDATE_DATES:
        existing_article["modified"] = SEO_UPDATE_DATES[existing_article["slug"]]
    if existing_article["slug"] in ARTICLE_LEADS:
        existing_article["lead"] = ARTICLE_LEADS[existing_article["slug"]]
    if existing_article["slug"] in RELATED_OVERRIDES:
        existing_article["related"] = RELATED_OVERRIDES[existing_article["slug"]]

for payload in NEW_ARTICLES:
    new_article: dict = {}
    apply_editorial_payload(new_article, payload)
    if new_article["slug"] in SEO_OVERRIDES:
        new_article["seo_title"] = SEO_OVERRIDES[new_article["slug"]]
    if new_article["slug"] in SEO_UPDATE_DATES:
        new_article["modified"] = SEO_UPDATE_DATES[new_article["slug"]]
    if new_article["slug"] in ARTICLE_LEADS:
        new_article["lead"] = ARTICLE_LEADS[new_article["slug"]]
    if new_article["slug"] in RELATED_OVERRIDES:
        new_article["related"] = RELATED_OVERRIDES[new_article["slug"]]
    ARTICLES.append(new_article)


CAREER = {"en": [
    ("Current", "Khomp", "Head of International Sales", "Leading global expansion with focus on SBC, AI-powered AMD, Genesys AppFoundry and international channel development."),
    ("North America", "Vocalcom", "VP Sales LATAM", "Led LATAM sales for cloud technology solutions."),
    ("Prior", "Resolutte", "CTO & CRO", "Led technology and revenue responsibilities for communication and CX enhancement solutions."),
    ("Prior", "CX Contact", "CEO", "Directed executive leadership for a contact center and customer experience operation."),
    ("Entrepreneurial", "Anew Brasil", "General Director & Board Member / CEO", "Founded the Brazilian arm, achieved significant revenue growth and won the CCEE public tender."),
    ("Mexico City", "Altitude Software", "Commercial Director, Latin America", "Relocated for 3+ years, expanded into new countries and presented on contact center virtualization in Bogotá."),
    ("Brazil", "Genesys", "Senior Sales Manager", "Served telecom, outsourcing and financial sectors while participating in the strategic GMK merger integration."),
    ("LATAM", "Acision", "Key Account Manager, Latin America", "Secured significant contracts and introduced new products for the region."),
    ("Early career", "CelPlan Technologies", "Sales Assistant", "Started in sales with a USA-based company before moving into broader regional responsibility."),
], "pt": [
    ("Atual", "Khomp", "Head of International Sales", "Liderança da expansão global com foco em SBC, AMD com IA, Genesys AppFoundry e desenvolvimento de canais internacionais."),
    ("América do Norte", "Vocalcom", "Vice-presidente de vendas para a América Latina", "Liderou as vendas de soluções de tecnologia em nuvem para a América Latina."),
    ("Anterior", "Resolutte", "CTO e CRO", "Liderou as áreas de tecnologia e receita em soluções de comunicação e experiência do cliente."),
    ("Anterior", "CX Contact", "CEO", "Conduziu a gestão executiva de uma operação de contact center e experiência do cliente."),
    ("Empreendedorismo", "Anew Brasil", "Diretor-geral e membro do conselho / CEO", "Fundou a operação brasileira, alcançou crescimento expressivo de receita e venceu a licitação da CCEE."),
    ("Cidade do México", "Altitude Software", "Diretor comercial para a América Latina", "Mudou-se para a Cidade do México por mais de três anos, expandiu a atuação para novos países e apresentou o tema de virtualização de contact centers em Bogotá."),
    ("Brasil", "Genesys", "Gerente sênior de vendas", "Atendeu os setores de telecomunicações, terceirização e serviços financeiros e participou da integração estratégica da fusão com a GMK."),
    ("América Latina", "Acision", "Gerente de contas estratégicas para a América Latina", "Conquistou contratos relevantes e introduziu novos produtos na região."),
    ("Início da carreira", "CelPlan Technologies", "Assistente de vendas", "Iniciou a carreira em vendas em uma empresa sediada nos Estados Unidos, antes de assumir responsabilidades regionais mais amplas."),
], "es": [
    ("Actual", "Khomp", "Head of International Sales", "Lidera la expansión global con foco en SBC, AMD con IA, Genesys AppFoundry y desarrollo de canales internacionales."),
    ("Norteamérica", "Vocalcom", "Vicepresidente de ventas para Latinoamérica", "Lideró las ventas de soluciones de tecnología en la nube para Latinoamérica."),
    ("Anterior", "Resolutte", "CTO y CRO", "Lideró las áreas de tecnología e ingresos en soluciones de comunicación y experiencia del cliente."),
    ("Anterior", "CX Contact", "CEO", "Dirigió la gestión ejecutiva de una operación de contact center y experiencia del cliente."),
    ("Emprendimiento", "Anew Brasil", "Director general y miembro del consejo / CEO", "Fundó la operación brasileña, logró un crecimiento significativo de ingresos y ganó la licitación de la CCEE."),
    ("Ciudad de México", "Altitude Software", "Director comercial para Latinoamérica", "Se trasladó a Ciudad de México durante más de tres años, amplió la presencia a nuevos países y presentó el tema de virtualización de contact centers en Bogotá."),
    ("Brasil", "Genesys", "Gerente sénior de ventas", "Atendió los sectores de telecomunicaciones, externalización y servicios financieros y participó en la integración estratégica de la fusión con GMK."),
    ("Latinoamérica", "Acision", "Gerente de cuentas estratégicas para Latinoamérica", "Consiguió contratos relevantes e introdujo nuevos productos en la región."),
    ("Inicio de la carrera", "CelPlan Technologies", "Asistente de ventas", "Comenzó su carrera en ventas en una empresa con sede en Estados Unidos, antes de asumir responsabilidades regionales más amplias."),
]}


ECOSYSTEM = [
    ("MEO/Altice", "Europe"),
    ("Concentrix", "Global"),
    ("Teleperformance", "Global"),
    ("Enghouse", "Global"),
    ("TIGO", "LATAM"),
    ("Genesys", "Global"),
    ("Five9", "North America"),
    ("Atento", "LATAM"),
    ("Vocalcom", "Global"),
    ("InConcert CX", "Global"),
    ("Collab", "Global"),
]


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def lang_url(lang: str, path: str = "") -> str:
    prefix = META[lang]["path"]
    if path:
        return f"/{prefix}{path}".replace("//", "/")
    return "/" if lang == "en" else f"/{prefix}"


def canonical(lang: str, path: str = "") -> str:
    return f"{BASE_URL}{lang_url(lang, path)}"


def display_date(lang: str, iso_date: str) -> str:
    value = datetime.strptime(iso_date, "%Y-%m-%d")
    if lang == "en":
        return value.strftime("%b %d, %Y").replace(" 0", " ")
    return value.strftime("%d/%m/%Y")


def article_path(lang: str, article: dict) -> str:
    return lang_url(lang, f"insights/{article['slug']}/")


def article_tags(lang: str, article: dict) -> list[str]:
    return [ARTICLE_TAG_LABELS.get(tag.casefold(), {}).get(lang, tag) for tag in article["tags"]]


def topic_path(lang: str, topic_slug: str) -> str:
    return lang_url(lang, f"topics/{topic_slug}/")


def gtag() -> str:
    return """    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-68E95X4DZT"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){dataLayer.push(arguments);}
      gtag('js', new Date());

      if (['www.luizterra.com.br', 'luizterra.com.br'].includes(window.location.hostname)) {
        gtag('config', 'G-68E95X4DZT');
        gtag('config', 'AW-18474840846');
      }
    </script>"""


def hreflang(path: str = "") -> str:
    links = [
        f'    <link rel="alternate" hreflang="en" href="{BASE_URL}{lang_url("en", path)}" />',
        f'    <link rel="alternate" hreflang="pt-BR" href="{BASE_URL}{lang_url("pt", path)}" />',
        f'    <link rel="alternate" hreflang="es" href="{BASE_URL}{lang_url("es", path)}" />',
        f'    <link rel="alternate" hreflang="x-default" href="{BASE_URL}{lang_url("en", path)}" />',
    ]
    return "\n".join(links)


def head(
    lang: str,
    page_title: str | None = None,
    description: str | None = None,
    path: str = "",
    page_type: str = "profile",
    article: dict | None = None,
) -> str:
    meta = META[lang]
    title = page_title or meta["title"]
    desc = description or meta["description"]
    og_type = "article" if page_type == "article" else "website"
    pdf_script = f'    <script src="{GROWTH_PDF_URL}" defer></script>\n' if page_type == "cx_resource" else ""
    preload = (
        '    <link rel="preload" href="/public/images/luiz-terra-executive-520.webp" as="image" type="image/webp" imagesrcset="/public/images/luiz-terra-executive-320.webp 320w, /public/images/luiz-terra-executive-520.webp 520w" imagesizes="(max-width: 768px) 100vw, 340px" fetchpriority="high" />\n'
        if page_type == "profile"
        else ""
    )
    article_meta = ""
    if page_type == "article" and article:
        article_meta = f"""
    <meta property="article:published_time" content="{article.get('published', DATE_PUBLISHED)}" />
    <meta property="article:modified_time" content="{article.get('modified', DATE_MODIFIED)}" />
    <meta property="article:author" content="{LINKEDIN}" />
    <meta property="article:section" content="{esc(article["category"][lang])}" />"""
    og_image = f"{BASE_URL}/public/og/{article['slug']}.png" if page_type == "article" and article else f"{BASE_URL}/public/og-image.png"
    og_width, og_height = 1200, 630
    og_alt = f"Luiz Terra, {COPY[lang]['headline']}"
    if page_type in ("ebook", "ebook_catalog"):
        og_image = f"{BASE_URL}{EBOOK['cover']}"
        og_width = og_height = 1254
        og_alt = f"{BOOK_TITLES[EBOOK['id']][lang]} - {EBOOK_COPY[lang]['subtitle']} - Luiz Terra"
        preload = f'    <link rel="preload" href="{EBOOK["cover"].replace(".webp", "-640.webp")}" as="image" type="image/webp" imagesrcset="{ebook_cover_srcset(EBOOK)}" imagesizes="{ebook_cover_sizes(page_type)}" fetchpriority="high" />\n'
    elif page_type == "mini_expert":
        og_image = f"{BASE_URL}{MINI_EXPERT['cover']}"
        og_width = og_height = 1080
        og_alt = MINI_EXPERT_COPY[lang]["heading"] + " - Luiz Terra"
    elif page_type == "consulting":
        og_image = f"{BASE_URL}{FIVERR['cover']}"
        og_width, og_height = 1280, 769
        og_alt = FIVERR_COPY[lang]["heading"] + " - Luiz Terra"
    return f"""  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(desc)}" />
    <meta name="author" content="Luiz Terra" />
    <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1" />
    <meta name="msvalidate.01" content="D32D665088441B4D7E0274D9B3AEC1A1" />
    <link rel="canonical" href="{canonical(lang, path)}" />
{hreflang(path)}
    <meta property="og:title" content="{esc(title)}" />
    <meta property="og:description" content="{esc(desc)}" />
    <meta property="og:url" content="{canonical(lang, path)}" />
    <meta property="og:type" content="{og_type}" />
    <meta property="og:site_name" content="Luiz Terra" />
    <meta property="og:locale" content="{meta["locale"]}" />
    <meta property="og:image" content="{og_image}" />
    <meta property="og:image:width" content="{og_width}" />
    <meta property="og:image:height" content="{og_height}" />
    <meta property="og:image:alt" content="{esc(og_alt)}" />
{article_meta}
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{esc(title)}" />
    <meta name="twitter:description" content="{esc(desc)}" />
    <meta name="twitter:image" content="{og_image}" />
    <link rel="icon" href="/public/favicon.svg" type="image/svg+xml" />
    <link rel="alternate" type="application/rss+xml" title="Luiz Terra Insights" href="{BASE_URL}/feed.xml" />
{preload}{gtag()}
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&family=Space+Grotesk:wght@500;600;700&display=optional" rel="stylesheet" media="print" onload="this.media='all'" />
    <noscript><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&family=Space+Grotesk:wght@500;600;700&display=optional" rel="stylesheet" /></noscript>
    <link rel="stylesheet" href="{CSS_URL}" />
    <link rel="stylesheet" href="{GROWTH_CSS_URL}" />
{pdf_script}    <script src="{GROWTH_SCRIPT_URL}" defer></script>
    <script type="application/ld+json">{schema_json(lang, path, page_type, article)}</script>
  </head>"""


def schema_json(lang: str, path: str, page_type: str, article: dict | None) -> str:
    url = canonical(lang, path)
    person = {
        "@type": "Person",
        "@id": f"{BASE_URL}/#luiz-terra",
        "name": "Luiz Terra",
        "description": META[lang]["description"],
        "image": {
            "@type": "ImageObject",
            "url": f"{BASE_URL}/public/images/luiz-terra-executive.jpg",
            "width": 900,
            "height": 900,
        },
        "jobTitle": "Head of International Sales",
        "worksFor": {"@type": "Organization", "name": "Khomp"},
        "email": f"mailto:{EMAIL}",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "São Paulo",
            "addressCountry": "Brazil",
        },
        "url": BASE_URL,
        "sameAs": [LINKEDIN],
        "knowsLanguage": ["Portuguese", "English", "Spanish"],
        "knowsAbout": [
            "Telecom",
            "Telecommunications",
            "Customer Experience",
            "Contact Center",
            "BPO",
            "Business Process Outsourcing",
            "CCaaS",
            "Contact Center as a Service",
            "Session Border Controller",
            "SBC",
            "SIP",
            "VoIP",
            "Cloud Communications",
            "Artificial Intelligence",
            "Answering Machine Detection",
            "AI-powered Answering Machine Detection",
            "Enterprise Sales",
            "Strategic Partnerships",
            "Go-to-Market",
            "Market Entry",
            "International Market Entry",
            "LATAM",
            "Nearshore CX",
        ],
    }
    website = {
        "@type": "WebSite",
        "@id": f"{BASE_URL}/#website",
        "url": f"{BASE_URL}/",
        "name": "Luiz Terra",
        "inLanguage": ["en", "pt-BR", "es"],
        "publisher": {"@id": f"{BASE_URL}/#luiz-terra"},
    }
    graph: list[dict] = [website, person]

    if page_type == "cx_resource":
        graph.append({"@type": "WebPage", "@id": f"{url}#webpage", "url": url,
                      "name": GROWTH_COPY[lang]["heading"], "description": GROWTH_COPY[lang]["description"],
                      "datePublished": GROWTH_MODIFIED, "dateModified": GROWTH_MODIFIED,
                      "inLanguage": META[lang]["lang"], "isAccessibleForFree": True,
                      "isPartOf": {"@id": f"{BASE_URL}/#website"},
                      "author": {"@id": f"{BASE_URL}/#luiz-terra"}})
    elif page_type == "ebook_catalog":
        graph.extend([
            {"@type": "CollectionPage", "@id": f"{url}#webpage", "url": url,
             "name": COLLECTION_COPY[lang]["title"], "description": COLLECTION_COPY[lang]["description"],
             "dateModified": GROWTH_MODIFIED,
             "inLanguage": META[lang]["lang"], "mainEntity": {"@id": f"{url}#books"},
             "isPartOf": {"@id": f"{BASE_URL}/#website"}},
            {"@type": "ItemList", "@id": f"{url}#books", "numberOfItems": len(EBOOKS),
             "itemListElement": [{"@type": "ListItem", "position": book["volume"], "item": {
                 "@type": "Book", "@id": f"{url}#{book['id']}", "name": BOOK_TITLES[book["id"]][lang],
                 "description": book["summary"][lang], "url": f"{url}#{book['id']}",
                 "author": {"@id": f"{BASE_URL}/#luiz-terra"}, "inLanguage": DELIVERY_LANGUAGES,
                 "numberOfPages": book["pages"], "bookFormat": "https://schema.org/EBook",
                 "image": f"{BASE_URL}{book['cover']}",
                 "identifier": {"@type": "PropertyValue", "propertyID": "Hotmart product ID", "value": book["hotmart_id"]},
                 "offers": {"@type": "Offer", "url": book["checkout"], "price": book["price"],
                            "priceCurrency": "BRL", "availability": "https://schema.org/InStock"},
             }} for book in EBOOKS]},
        ])
    elif page_type == "consulting":
        copy = FIVERR_COPY[lang]
        graph.extend([
            {"@type": "WebPage", "@id": f"{url}#webpage", "url": url,
             "name": copy["title"], "description": copy["description"],
             "dateModified": FIVERR["modified"], "inLanguage": META[lang]["lang"],
             "mainEntity": {"@id": f"{url}#service"}},
            {"@type": "Service", "@id": f"{url}#service", "name": copy["heading"],
             "description": copy["summary"], "url": url, "serviceType": "Customer service KPI consulting",
             "image": f"{BASE_URL}{FIVERR['cover']}", "availableLanguage": "pt-BR",
             "provider": {"@id": f"{BASE_URL}/#luiz-terra"},
             "offers": {"@type": "Offer", "url": FIVERR["url"], "price": FIVERR["price"],
                        "priceCurrency": FIVERR["currency"], "description": copy["terms"]}},
            {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in copy["faq"]]},
        ])
    elif page_type == "bonus":
        graph.append({"@type": "WebPage", "@id": f"{url}#webpage", "url": url,
                      "name": BONUS_COPY[lang]["title"], "description": BONUS_COPY[lang]["description"],
                      "dateModified": FIVERR["modified"], "inLanguage": META[lang]["lang"]})
    elif page_type == "mini_expert":
        copy = MINI_EXPERT_COPY[lang]
        graph.extend([
            {"@type": "WebPage", "@id": f"{url}#webpage", "url": url,
             "name": copy["title"], "description": copy["description"],
             "dateModified": MINI_EXPERT["modified"], "inLanguage": META[lang]["lang"],
             "mainEntity": {"@id": f"{url}#service"}},
            {"@type": "Service", "@id": f"{url}#service", "name": copy["heading"],
             "description": copy["summary"], "url": url, "serviceType": "AI assistant subscription",
             "image": f"{BASE_URL}{MINI_EXPERT['cover']}", "availableLanguage": "pt-BR",
             "provider": {"@id": f"{BASE_URL}/#luiz-terra"},
             "offers": {"@type": "Offer", "url": MINI_EXPERT["checkout"],
                        "price": MINI_EXPERT["price"], "priceCurrency": MINI_EXPERT["currency"],
                        "description": copy["terms"], "availability": "https://schema.org/InStock",
                        "priceSpecification": {"@type": "UnitPriceSpecification",
                                               "price": MINI_EXPERT["price"], "priceCurrency": "BRL",
                                               "billingDuration": "P1M", "unitText": "MONTH"}}},
            {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in copy["faq"]
            ]},
        ])
    elif page_type == "ebook":
        graph.extend([
            {
                "@type": "WebPage", "@id": f"{url}#webpage", "url": url,
                "name": EBOOK_COPY[lang]["title"], "description": EBOOK_COPY[lang]["description"],
                "inLanguage": META[lang]["lang"], "dateModified": SEO_MODIFIED,
                "mainEntity": {"@id": f"{BASE_URL}/{EBOOK['path']}#book"},
            },
            {
                "@type": ["Book", "Product"], "@id": f"{BASE_URL}/{EBOOK['path']}#book",
                "name": BOOK_TITLES[EBOOK["id"]][lang], "description": EBOOK_COPY[lang]["description"],
                "brand": {"@type": "Brand", "name": "Luiz Terra"}, "sku": EBOOKS[0]["hotmart_id"],
                "author": {"@id": f"{BASE_URL}/#luiz-terra"}, "inLanguage": DELIVERY_LANGUAGES,
                "bookFormat": "https://schema.org/EBook", "numberOfPages": 27,
                "image": f"{BASE_URL}{EBOOK['cover']}", "url": url,
                "offers": {"@type": "Offer", "url": EBOOK["checkout"], "price": EBOOK["price"],
                           "priceCurrency": "BRL", "availability": "https://schema.org/InStock"},
            },
            {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in EBOOK_COPY[lang]["faq"]
            ]},
        ])
    elif page_type == "article" and article:
        graph.extend(
            [
                {
                    "@type": "BlogPosting",
                    "@id": f"{url}#article",
                    "mainEntityOfPage": {"@type": "WebPage", "@id": url},
                    "headline": article["title"][lang],
                    "description": article["summary"][lang],
                    "image": f"{BASE_URL}/public/og/{article['slug']}.png",
                    "datePublished": article.get("published", DATE_PUBLISHED),
                    "dateModified": article.get("modified", DATE_MODIFIED),
                    "inLanguage": META[lang]["lang"],
                    "author": {"@id": f"{BASE_URL}/#luiz-terra"},
                    "publisher": {"@id": f"{BASE_URL}/#luiz-terra"},
                    "articleSection": article["category"][lang],
                    "keywords": article_tags(lang, article),
                    **({"isBasedOn": article["source_url"]} if article.get("source_url") else {}),
                },
                {
                    "@type": "BreadcrumbList",
                    "@id": f"{url}#breadcrumb",
                    "itemListElement": [
                        {
                            "@type": "ListItem",
                            "position": 1,
                            "name": "Luiz Terra",
                            "item": canonical(lang),
                        },
                        {
                            "@type": "ListItem",
                            "position": 2,
                            "name": "Insights",
                            "item": canonical(lang, "insights/"),
                        },
                        {
                            "@type": "ListItem",
                            "position": 3,
                            "name": article["title"][lang],
                            "item": url,
                        },
                    ],
                },
            ]
        )
        faq_items = ARTICLE_ENHANCEMENTS[article["slug"]][lang]["faq"]
        graph.append(
            {
                "@type": "FAQPage",
                "@id": f"{url}#faq",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": question,
                        "acceptedAnswer": {"@type": "Answer", "text": answer},
                    }
                    for question, answer in faq_items
                ],
            }
        )
    elif page_type == "collection":
        graph.append(
            {
                "@type": "CollectionPage",
                "@id": f"{url}#collection",
                "url": url,
                "name": INSIGHTS_META[lang]["title"],
                "description": INSIGHTS_META[lang]["description"],
                "inLanguage": META[lang]["lang"],
                "author": {"@id": f"{BASE_URL}/#luiz-terra"},
                "isPartOf": {"@id": f"{BASE_URL}/#website"},
            }
        )
    elif page_type == "topic" and article:
        graph.extend(
            [
                {
                    "@type": "CollectionPage",
                    "@id": f"{url}#topic",
                    "url": url,
                    "name": article["title"][lang],
                    "description": article["description"][lang],
                    "inLanguage": META[lang]["lang"],
                    "author": {"@id": f"{BASE_URL}/#luiz-terra"},
                    "isPartOf": {"@id": f"{BASE_URL}/#website"},
                    "dateModified": SCHEMA_DATE_MODIFIED,
                    "mainEntity": {
                        "@type": "ItemList",
                        "itemListElement": [
                            {
                                "@type": "ListItem",
                                "position": position,
                                "url": canonical(lang, f"insights/{slug}/"),
                            }
                            for position, slug in enumerate(article["articles"], 1)
                        ],
                    },
                },
                {
                    "@type": "BreadcrumbList",
                    "@id": f"{url}#breadcrumb",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Luiz Terra", "item": canonical(lang)},
                        {"@type": "ListItem", "position": 2, "name": article["title"][lang], "item": url},
                    ],
                },
            ]
        )
    elif page_type == "bio":
        graph.extend(
            [
                {
                    "@type": "ProfilePage",
                    "@id": f"{url}#profile",
                    "url": url,
                    "name": EXECUTIVE_BIO["title"][lang],
                    "description": EXECUTIVE_BIO["description"][lang],
                    "dateCreated": SCHEMA_DATE_CREATED,
                    "dateModified": SCHEMA_DATE_MODIFIED,
                    "inLanguage": META[lang]["lang"],
                    "mainEntity": {"@id": f"{BASE_URL}/#luiz-terra"},
                    "isPartOf": {"@id": f"{BASE_URL}/#website"},
                },
                {
                    "@type": "BreadcrumbList",
                    "@id": f"{url}#breadcrumb",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Luiz Terra", "item": canonical(lang)},
                        {"@type": "ListItem", "position": 2, "name": UI[lang]["bio"], "item": url},
                    ],
                },
            ]
        )
    else:
        graph.extend(
            [
                {
                    "@type": "ProfilePage",
                    "@id": f"{url}#profile",
                    "url": url,
                    "name": META[lang]["title"],
                    "description": META[lang]["description"],
                    "dateCreated": SCHEMA_DATE_CREATED,
                    "dateModified": f"{GROWTH_MODIFIED}T00:00:00-03:00",
                    "inLanguage": META[lang]["lang"],
                    "mainEntity": {"@id": f"{BASE_URL}/#luiz-terra"},
                    "isPartOf": {"@id": f"{BASE_URL}/#website"},
                },
                {
                    "@type": "FAQPage",
                    "@id": f"{url}#faq",
                    "mainEntity": [
                        {
                            "@type": "Question",
                            "name": question,
                            "acceptedAnswer": {"@type": "Answer", "text": answer},
                        }
                        for question, answer in HOME_FAQ[lang]
                    ],
                },
            ]
        )

    if page_type in ("ebook_catalog", "ebook", "mini_expert", "consulting", "bonus", "cx_resource"):
        label = {
            "ebook_catalog": COLLECTION_COPY[lang]["modal_title"], "ebook": BOOK_TITLES[EBOOK["id"]][lang],
            "mini_expert": MINI_EXPERT["name"], "consulting": FIVERR_COPY[lang]["heading"],
            "bonus": BONUS_COPY[lang]["heading"],
            "cx_resource": GROWTH_COPY[lang]["heading"],
        }[page_type]
        graph.append({"@type": "BreadcrumbList", "@id": f"{url}#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Luiz Terra", "item": canonical(lang)},
            {"@type": "ListItem", "position": 2, "name": label, "item": url},
        ]})

    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=6)


def nav(lang: str, current_path: str = "") -> str:
    c = COPY[lang]
    menu_label = {"en": "Open navigation menu", "pt": "Abrir menu de navegação", "es": "Abrir menú de navegación"}[lang]
    home = lang_url(lang)
    section = lambda anchor: f"#{anchor}" if current_path == "" else f"{home}#{anchor}"
    nav_items = [
        (section("impact"), c["nav"][0]),
        (section("expertise"), c["nav"][1]),
        (lang_url(lang, "insights/"), c["nav"][2]),
        (lang_url(lang, "executive-bio/"), UI[lang]["bio"]),
        (section("speaking"), c["nav"][3]),
        (section("contact"), c["nav"][4]),
        (lang_url(lang, COLLECTION_PATH), {"pt": "eBooks e serviços", "en": "eBooks & services", "es": "eBooks y servicios"}[lang]),
    ]
    links = "\n".join(f'        <a href="{href}">{esc(label)}</a>' for href, label in nav_items)
    lang_links = "\n".join(
        f'          <a href="{lang_url(code, current_path)}" class="{"is-active" if code == lang else ""}" aria-current="{"page" if code == lang else "false"}">{label}</a>'
        for code, label in [("en", "EN"), ("pt", "PT"), ("es", "ES")]
    )
    return f"""    <nav class="site-nav" aria-label="{esc(UI[lang]['nav_label'])}">
      <a class="brand" href="{lang_url(lang)}" aria-label="{esc(UI[lang]['home_label'])}">LT</a>
      <button class="nav-toggle" type="button" aria-label="{esc(menu_label)}" aria-expanded="false" aria-controls="nav-links">
        <span></span>
        <span></span>
      </button>
      <div class="nav-links" id="nav-links">
{links}
        <div class="language-switcher" aria-label="{esc(UI[lang]['language_label'])}">
{lang_links}
        </div>
        <a class="nav-cta" href="mailto:{EMAIL}?subject={quote(UI[lang]['contact_subject'])}">{esc(c["primary_cta"])}</a>
      </div>
    </nav>"""


def ebook_cover_srcset(book: dict) -> str:
    return ", ".join(f"{book['cover'].replace('.webp', f'-{width}.webp')} {width}w" for width in (320, 640, 960)) + f", {book['cover']} 1254w"


def ebook_cover_sizes(placement: str) -> str:
    if placement == "article":
        return "104px"
    if placement == "resource":
        return "(max-width: 480px) 170px, (max-width: 768px) 120px, 180px"
    if placement == "introduction":
        return "(max-width: 640px) 42vw, 220px"
    if placement == "ebook":
        return "(max-width: 768px) 86vw, 460px"
    if placement == "bonus":
        return "88px"
    return "(max-width: 768px) 88vw, (max-width: 1100px) 44vw, 360px"


def ebook_cover_attributes(book: dict, placement: str) -> str:
    return f'src="{book["cover"].replace(".webp", "-640.webp")}" srcset="{ebook_cover_srcset(book)}" sizes="{ebook_cover_sizes(placement)}"'


def hotmart_checkout(url: str, placement: str) -> str:
    # Hotmart SCK accepts up to 30 characters; underscores are reserved.
    code = f"luizterra-site-{placement.replace('_', '-')}"
    if len(code) > 30 or any(char not in "abcdefghijklmnopqrstuvwxyz0123456789-" for char in code):
        raise ValueError("Unsupported Hotmart placement")
    parts = urlsplit(url)
    query = dict(parse_qsl(parts.query, keep_blank_values=True))
    query["sck"] = code
    return urlunsplit(parts._replace(query=urlencode(query)))


def resource_feature(lang: str, placement: str) -> str:
    c = GROWTH_COPY[lang]
    return f'''      <section class="cx-band" aria-labelledby="cx-resource-feature-title"><div class="cx-band-inner">
        <div><p class="eyebrow">{esc(c['label'])}</p><h2 id="cx-resource-feature-title">{esc(c['band_title'])}</h2><p>{esc(c['band_text'])}</p></div>
        <a class="button primary" href="{lang_url(lang, GROWTH_PATH)}" data-cx-resource-link="{placement}">{esc(c['free_cta'])} <span aria-hidden="true">&#8594;</span></a>
      </div></section>'''


def contextual_offer(lang: str, article: dict) -> str:
    c = GROWTH_COPY[lang]
    track = article_track(article)
    book = next(book for book in EBOOKS if book["id"] == track["book"])
    return f'''          <section class="cx-context" aria-labelledby="cx-context-title">
            <p class="eyebrow">{esc(c['label'])}</p><h2 id="cx-context-title">{esc(c['context_title'])}</h2><p>{esc(c['context_text'])}</p>
            <a class="button primary" href="{lang_url(lang, GROWTH_PATH)}?topic={track['id']}" data-cx-resource-link="article">{esc(c['free_cta'])} <span aria-hidden="true">&#8594;</span></a>
            <div class="cx-context-book" data-ebook-product data-product-placement="article" data-ebook-id="{book['id']}" data-ebook-title="{esc(book['name'])}" data-hotmart-product-id="{book['hotmart_id']}">
              <img {ebook_cover_attributes(book, 'article')} width="1254" height="1254" alt="{esc(BOOK_TITLES[book['id']][lang])} - Luiz Terra" loading="lazy" />
              <div><h3>{esc(BOOK_TITLES[book['id']][lang])}</h3><p>{esc(book['summary'][lang])}</p><strong>{book['price_label']}</strong><br />
                <a class="button secondary" href="{hotmart_checkout(book['checkout'], 'article')}" target="_blank" rel="noopener" data-ebook-checkout="article">{esc(c['buy'])} <span aria-hidden="true">&#8599;</span></a>
                <p class="cx-result-note">{esc(c['editions'])}</p></div>
            </div>
          </section>'''


def render_resource(lang: str) -> str:
    c = GROWTH_COPY[lang]
    options = "".join(f'<option value="{track["id"]}">{esc(track["label"][lang])}</option>' for track in TRACKS)
    panels = []
    for track in TRACKS:
        key = track["id"]
        book = next(book for book in EBOOKS if book["id"] == track["book"])
        checks = "".join(f'<label class="cx-check"><input type="checkbox" name="ready" value="{index}" /><span>{esc(check[0])}</span></label>' for index, check in enumerate(track["checks"][lang]))
        readings = "".join(f'<li><a href="{article_path(lang, article)}">{esc(article["title"][lang])}</a></li>' for slug in track["articles"] for article in ARTICLES if article["slug"] == slug)
        services = f'''<section class="cx-service-paths" aria-labelledby="cx-services-title"><h3 id="cx-services-title">{esc(c['service'])}</h3>
          <div class="cx-service-row"><div><a href="{lang_url(lang, MINI_EXPERT['path'])}" data-mini-expert-link="resource" data-mini-expert-id="{MINI_EXPERT['id']}" data-mini-expert-title="{esc(MINI_EXPERT['name'])}" data-hotmart-product-id="{MINI_EXPERT['hotmart_id']}">{esc(c['ai'])} &#8594;</a><p>{MINI_EXPERT['price_label']} {esc(MINI_EXPERT_COPY[lang]['month'])}</p></div>
          <div><a href="{lang_url(lang, FIVERR['path'])}" data-fiverr-link="resource">{esc(c['consulting'])} &#8594;</a><p>{FIVERR['price_label']} · {esc(FIVERR_COPY[lang]['unit'])}</p></div></div>
          <p class="cx-result-note">{esc(c['service_note'])}</p><p class="cx-result-note">{esc(c['bonus'])} <a href="{lang_url(lang, BONUS_PATH)}" data-bonus-link="resource">{esc(BONUS_COPY[lang]['cta'])} &#8594;</a></p></section>''' if key == "metrics" else ""
        panels.append(f'''      <section class="cx-track" data-cx-track="{key}" aria-labelledby="cx-{key}-title">
        <h2 id="cx-{key}-title">{esc(track['label'][lang])}</h2>
        <form><fieldset><legend>{esc(c['ready'])}</legend>{checks}</fieldset>
          <button class="button primary cx-generate" type="submit" disabled>{esc(c['generate'])} <span aria-hidden="true">&#8594;</span></button>
        </form>
        <section class="cx-result" data-cx-result hidden tabindex="-1" aria-labelledby="cx-{key}-result-title">
          <h3 id="cx-{key}-result-title">{esc(c['result'])}</h3><p data-cx-maintenance hidden>{esc(c['maintenance'])}</p>
          <ol data-cx-actions></ol><p>{esc(c['cadence'])}</p><p class="cx-result-note">{esc(c['result_note'])}</p>
          <button class="button secondary" type="button" data-cx-download disabled>{esc(c['download'])} <span aria-hidden="true">&#8595;</span></button>
          <p class="cx-status" data-cx-status role="status" aria-live="polite"></p>
        </section>
        <section class="cx-recommendation" aria-labelledby="cx-{key}-book-title" data-ebook-product data-product-placement="resource" data-ebook-id="{book['id']}" data-ebook-title="{esc(book['name'])}" data-hotmart-product-id="{book['hotmart_id']}">
          <img {ebook_cover_attributes(book, 'resource')} width="1254" height="1254" alt="{esc(BOOK_TITLES[book['id']][lang])} - Luiz Terra" loading="lazy" />
          <div><p class="eyebrow">{esc(c['book'])}</p><h3 id="cx-{key}-book-title">{esc(BOOK_TITLES[book['id']][lang])}</h3><p>{esc(book['summary'][lang])}</p>
            <p class="cx-price">{book['price_label']}</p><a class="button ebook-buy" href="{hotmart_checkout(book['checkout'], 'resource')}" target="_blank" rel="noopener" data-ebook-checkout="resource">{esc(c['buy'])} <span aria-hidden="true">&#8599;</span></a>
            <small>{esc(c['editions'])}</small><small>{esc(COLLECTION_COPY[lang]['note'])}</small></div>
        </section>
{services}
        <section class="cx-reading" aria-labelledby="cx-{key}-reading-title"><h3 id="cx-{key}-reading-title">{esc(c['reading'])}</h3><ul>{readings}</ul></section>
      </section>''')
    data = {"lang": lang, "tracks": {track["id"]: track["checks"][lang] for track in TRACKS},
            "evidence": c["evidence"], "cadence": c["cadence"], "downloaded": c["downloaded"],
            "download_error": c["download_error"], "download_loading": c["download_loading"],
            "pdf_library": "/public/vendor/pdf-lib-1.17.1/pdf-lib.min.js",
            "pdf_copy": {**PDF_COPY[lang], **{key: c[key] for key in ("heading", "label", "evidence", "cadence", "maintenance")}},
            "pdf_topics": {track["id"]: {"label": track["label"][lang], "relatedTitle": BOOK_TITLES[track["book"]][lang],
                            "relatedUrl": canonical(lang, COLLECTION_PATH) + "#" + track["book"]} for track in TRACKS}}
    data_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f'''<!DOCTYPE html>
<html lang="{META[lang]['lang']}">
{head(lang, c['title'], c['description'], GROWTH_PATH, 'cx_resource')}
  <body class="cx-resource-page">
{nav(lang, GROWTH_PATH)}
    <main class="cx-resource-main" data-cx-resource><div class="cx-resource-inner">
      <header class="cx-resource-header"><p class="eyebrow">{esc(c['label'])}</p><h1>{esc(c['heading'])}</h1><p class="cx-resource-intro">{esc(c['intro'])}</p><p class="cx-resource-privacy">{esc(c['privacy'])}</p></header>
      <div class="cx-resource-toolbar"><label for="cx-priority">{esc(c['topic'])}</label><select id="cx-priority">{options}</select></div>
      <noscript><p>{esc(c['noscript'])}</p></noscript>
{''.join(panels)}
      <p><a class="cx-catalog-link" href="{lang_url(lang, COLLECTION_PATH)}" data-ebook-placement="resource">{esc(c['catalog'])} &#8594;</a></p>
    </div></main>
{footer(lang, promote=False)}
    <script type="application/json" id="cx-plan-data">{data_json}</script>
    <script src="{SCRIPT_URL}"></script>
  </body>
</html>
'''


def mini_expert_promotion(lang: str) -> str:
    c = MINI_EXPERT_COPY[lang]
    promo = MINI_EXPERT_PROMOTION[lang]
    club = CLUB_COPY[lang]
    path = lang_url(lang, MINI_EXPERT["path"])
    identity = f'data-mini-expert-id="{MINI_EXPERT["id"]}" data-mini-expert-title="{esc(MINI_EXPERT["name"])}" data-hotmart-product-id="{MINI_EXPERT["hotmart_id"]}"'
    price = f'{MINI_EXPERT["price_label"]} <small>{esc(c["month"])}</small>'
    return f"""
    <aside class="offer-announcement" aria-label="{esc(c['heading'])}" {identity}>
      <a href="{path}" data-mini-expert-link="announcement">
        <span class="offer-announcement-copy"><small>{esc(c['label'])}</small><strong>{esc(c['heading'])}</strong></span>
        <span class="offer-announcement-price">{price}</span>
        <span class="offer-announcement-action">{esc(c['discover'])}<span aria-hidden="true"> &#8594;</span></span>
      </a>
    </aside>
    <dialog class="offer-modal" id="mini-expert-introduction" aria-labelledby="mini-expert-introduction-title" aria-describedby="mini-expert-introduction-description" {identity}>
      <button type="button" class="offer-modal-close" data-offer-close="close_icon" aria-label="{esc(promo['close'])}" title="{esc(promo['close'])}" autofocus>&times;</button>
      <div class="offer-modal-heading">
        <img src="{MINI_EXPERT['cover']}" width="1080" height="1080" alt="" loading="lazy" />
        <div><p class="eyebrow">{esc(c['label'])}</p><h2 id="mini-expert-introduction-title">{esc(c['heading'])}</h2></div>
      </div>
      <p id="mini-expert-introduction-description">{esc(promo['summary'])}</p>
      <p class="offer-modal-price">{price}</p>
      <p class="offer-modal-bonus">{esc(promo['bonus'])}</p>
      <a class="button primary" href="{path}" data-mini-expert-link="introduction">{esc(c['discover'])} <span aria-hidden="true">&#8594;</span></a>
      <a class="club-choice" href="{CLUB['url']}">
        <span><strong>{esc(CLUB['name'])}</strong><small>{esc(club['short'])}</small></span>
        <span>{CLUB['price_label']} {esc(c['month'])} <span aria-hidden="true">&#8594;</span></span>
      </a>
      <button class="offer-continue" type="button" data-offer-close="continue_button">{esc(promo['continue'])}</button>
    </dialog>"""


def footer(lang: str, promote: bool = True) -> str:
    c = COPY[lang]
    return f"""    <footer class="site-footer">
      <div>
        <p>© 2026 Luiz Terra. {esc(UI[lang]['rights'])}</p>
        <small>{esc(c["footer"])}</small>
      </div>
      <div class="footer-links" aria-label="{esc(UI[lang]['footer_label'])}">
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
        <a href="{lang_url(lang, COLLECTION_PATH)}">{esc(UI[lang]['collection_label'])}</a>
        <a href="{lang_url(lang, GROWTH_PATH)}" data-cx-resource-link="footer">{esc(GROWTH_COPY[lang]['heading'])}</a>
        <a href="{lang_url(lang, MINI_EXPERT['path'])}" data-mini-expert-link="footer" data-mini-expert-id="{MINI_EXPERT['id']}" data-mini-expert-title="{esc(MINI_EXPERT['name'])}" data-hotmart-product-id="{MINI_EXPERT['hotmart_id']}">Mini Expert</a>
        <a href="{lang_url(lang, FIVERR['path'])}" data-fiverr-link="footer">{esc(FIVERR_COPY[lang]['discover'])}</a>
        <a href="{lang_url(lang, BONUS_PATH)}" data-bonus-link="footer">{esc(BONUS_COPY[lang]['cta'])}</a>
      </div>
    </footer>{mini_expert_promotion(lang) if promote else ''}"""


def render_home(lang: str) -> str:
    c = COPY[lang]
    featured_slugs = [
        "voice-ai-telecom-discipline",
        "new-cx-stack-telecom-contact-centers",
        "ai-contact-centers-roi",
        "bpos-evaluate-telecom-infrastructure-partners",
        "brazil-customer-service-outsourcing",
        "future-of-sbcs-cloud-contact-centers",
    ]
    featured_articles = [article for slug in featured_slugs for article in ARTICLES if article["slug"] == slug]
    impact_cards = "\n".join(
        f"""            <article>
              <span>{idx:02d}</span>
              <h3>{esc(title)}</h3>
              <p>{esc(body)}</p>
            </article>"""
        for idx, (title, body) in enumerate(IMPACTS[lang], 1)
    )
    profile = "\n".join(f"            <p>{esc(p)}</p>" for p in c["profile"])
    career = "\n".join(
        f"""            <article>
              <time>{esc(time)}</time>
              <div>
                <h3>{esc(company)}</h3>
                <p class="role">{esc(role)}</p>
                <p>{esc(text)}</p>
              </div>
            </article>"""
        for time, company, role, text in CAREER[lang]
    )
    insights = "\n".join(
        f"""            <article data-article-slug="{article["slug"]}" data-category="{esc(article["category"][lang])}">
              <span>{esc(article["category"][lang])}</span>
              <h3>{esc(article["title"][lang])}</h3>
              <p>{esc(article["summary"][lang])}</p>
              <div class="card-meta"><time datetime="{article.get('published', DATE_PUBLISHED)}">{display_date(lang, article.get('published', DATE_PUBLISHED))}</time><span>{esc(article.get('reading', ARTICLE_LABELS[lang]['reading'])[lang] if isinstance(article.get('reading'), dict) else ARTICLE_LABELS[lang]['reading'])}</span></div>
              <a href="{article_path(lang, article)}">{esc(UI[lang]["read_article"])}</a>
            </article>"""
        for article in featured_articles
    )
    topic_cards = "\n".join(
        f"""            <article>
              <span>{idx:02d}</span>
              <h3>{esc(topic["title"][lang])}</h3>
              <p>{esc(topic["description"][lang])}</p>
              <a href="{topic_path(lang, topic['slug'])}">{esc(UI[lang]["explore_topic"])}</a>
            </article>"""
        for idx, topic in enumerate(TOPICS, 1)
    )
    regions = {"en": {}, "pt": {"Europe": "Europa", "North America": "América do Norte"}, "es": {"Europe": "Europa", "North America": "Norteamérica"}}[lang]
    ecosystem = "\n".join(
        f'            <article><strong>{esc(name)}</strong><span>{esc(regions.get(region, region))}</span></article>'
        for name, region in ECOSYSTEM
    )
    presence_cards = "\n".join(f"            <article>{esc(item)}</article>" for item in c["presence"])
    focus_cards = "\n".join(
        f'<article><span aria-hidden="true">{icon}</span><h3>{esc(title)}</h3><p>{esc(text)}</p></article>'
        for icon, (title, text) in zip(("◎", "◇", "↗"), c["focus"])
    )
    home_faq = "\n".join(
        f"""            <details>
              <summary>{esc(question)}</summary>
              <p>{esc(answer)}</p>
            </details>"""
        for question, answer in HOME_FAQ[lang]
    )
    return f"""<!DOCTYPE html>
<html lang="{META[lang]["lang"]}">
{head(lang)}
  <body>
{nav(lang)}
    <main id="top">
      <section class="hero" aria-labelledby="hero-title">
        <div class="hero-grid">
          <div class="hero-copy">
            <p class="eyebrow">{esc(c["hero_eyebrow"])}</p>
            <h1 id="hero-title">Luiz Terra</h1>
            <p class="hero-role">{esc(c["headline"])}</p>
            <p class="hero-subline">{esc(c["subheadline"])}</p>
            <p class="hero-support">{esc(c["support"])}</p>
            <div class="hero-actions" aria-label="{esc(UI[lang]['primary_actions'])}">
              <a class="button primary" href="mailto:{EMAIL}?subject={quote(UI[lang]['contact_subject'])}">{esc(c["primary_cta"])}</a>
              <a class="button secondary" href="{LINKEDIN}" target="_blank" rel="noopener">{esc(c["secondary_cta"])}</a>
              <a class="button tertiary" href="{lang_url(lang, 'executive-bio/')}">{esc(c["bio_cta"])}</a>
            </div>
          </div>
          <aside class="hero-panel hero-profile" aria-label="{esc(c['current_label'])}">
            <picture>
              <source type="image/webp" srcset="/public/images/luiz-terra-executive-320.webp 320w, /public/images/luiz-terra-executive-520.webp 520w" sizes="(max-width: 768px) 100vw, 340px" />
              <img src="/public/images/luiz-terra-executive.jpg" alt="Luiz Terra, {esc(c['headline'])}" width="520" height="520" fetchpriority="high" decoding="async" draggable="false" />
            </picture>
            <div>
              <span>{esc(c["current_label"])}</span>
              <strong>{esc(c['current_role'])}</strong>
              <p>{esc(c["current_text"])}</p>
            </div>
          </aside>
        </div>
        <div class="ticker" aria-label="{esc(UI[lang]['sectors'])}">
          <div class="ticker-track">
            {"".join(f"<span>{esc(item)}</span>" for item in c['ticker'] * 2)}
          </div>
        </div>
      </section>
{resource_feature(lang, 'home')}
      <section class="content-section section-reveal" id="about" aria-labelledby="about-title">
        <div class="section-label">{esc(c["profile_label"])}</div>
        <div class="section-body">
          <h2 id="about-title">{esc(c["profile_title"])}</h2>
          <div class="copy-stack">
{profile}
          </div>
          <div class="stats" aria-label="{esc(UI[lang]['career_stats'])}">
            <article><strong>28+</strong><span>{esc(c["stats"][0])}</span></article>
            <article><strong>4</strong><span>{esc(c["stats"][1])}</span></article>
            <article><strong>USD 2M+</strong><span>{esc(c["stats"][2])}</span></article>
          </div>
        </div>
      </section>
      <section class="content-section section-reveal" id="impact" aria-labelledby="impact-title">
        <div class="section-label">{esc(c["impact_label"])}</div>
        <div class="section-body">
          <h2 id="impact-title">{esc(c["impact_title"])}</h2>
          <div class="impact-grid">
{impact_cards}
          </div>
        </div>
      </section>
      <section class="content-section section-reveal" id="career" aria-labelledby="career-title">
        <div class="section-label">{esc(c['career_label'])}</div>
        <div class="section-body">
          <h2 id="career-title">{esc(c["career_title"])}</h2>
          <div class="timeline">
{career}
          </div>
        </div>
      </section>
      <section class="content-section section-reveal" id="expertise" aria-labelledby="expertise-title">
        <div class="section-label">{esc(c['expertise_label'])}</div>
        <div class="section-body">
          <h2 id="expertise-title">{esc(c["expertise_title"])}</h2>
          <div class="chips" aria-label="{esc(UI[lang]['skills_label'])}">
            {"".join(f"<span>{esc(item)}</span>" for item in c['skills'])}
          </div>
          <div class="focus-grid">
{focus_cards}
          </div>
        </div>
      </section>
      <section class="content-section section-reveal" id="insights" aria-labelledby="insights-title">
        <div class="section-label">{esc(UI[lang]['insights_heading'])}</div>
        <div class="section-body">
          <h2 id="insights-title">{esc(c["insights_title"])}</h2>
          <div class="insight-grid" id="insight-grid">
{insights}
          </div>
          <p class="section-link"><a href="{lang_url(lang, 'insights/')}">{esc(UI[lang]["insights_heading"])} →</a></p>
        </div>
      </section>
      <section class="content-section section-reveal" id="topics" aria-labelledby="topics-title">
        <div class="section-label">{esc(UI[lang]["topics"])}</div>
        <div class="section-body">
          <h2 id="topics-title">{esc(UI[lang]["topics"])}</h2>
          <div class="topic-grid">
{topic_cards}
          </div>
        </div>
      </section>
{club_feature(lang)}
{mini_expert_feature(lang, 'home')}
{fiverr_feature(lang, 'home')}
{bonus_feature(lang)}
      <section class="content-section section-reveal" id="speaking" aria-labelledby="speaking-title">
        <div class="section-label">{esc(c["speaking_label"])}</div>
        <div class="section-body">
          <h2 id="speaking-title">{esc(c["speaking_title"])}</h2>
          <p class="section-intro">{esc(c["speaking_intro"])}</p>
          <div class="presence-grid">
{presence_cards}
          </div>
        </div>
      </section>
      <section class="content-section section-reveal" id="clients" aria-labelledby="clients-title">
        <div class="section-label">{esc(c["ecosystem_label"])}</div>
        <div class="section-body">
          <h2 id="clients-title">{esc(c["ecosystem_title"])}</h2>
          <p class="section-intro">{esc(c["ecosystem_intro"])}</p>
          <div class="account-grid">
{ecosystem}
          </div>
          <p class="reference-note">{esc(c["ecosystem_disclaimer"])}</p>
        </div>
      </section>
      <section class="content-section section-reveal" id="faq" aria-labelledby="faq-title">
        <div class="section-label">FAQ</div>
        <div class="section-body">
          <h2 id="faq-title">{esc(ARTICLE_LABELS[lang]["faq"])}</h2>
          <div class="faq-list">
{home_faq}
          </div>
        </div>
      </section>
      <section class="contact-section section-reveal" id="contact" aria-labelledby="contact-title">
        <div class="contact-card">
          <p class="eyebrow">{esc(c["contact_label"])}</p>
          <h2 id="contact-title">{esc(c["contact_title"])}</h2>
          <p class="contact-lead">{esc(c["contact_lead"])}</p>
          <div class="contact-options">
            <a id="email-link" href="mailto:{EMAIL}" data-user="contact" data-domain="luizterra.com.br"><span aria-hidden="true">✉</span><strong>{esc(UI[lang]['email'])}</strong><small id="email-text">{EMAIL}</small></a>
            <a href="{LINKEDIN}" target="_blank" rel="noopener"><span aria-hidden="true">in</span><strong>LinkedIn</strong><small>linkedin.com/in/lterra</small></a>
            <a href="https://cal.read.ai/lterra01" target="_blank" rel="noopener"><span aria-hidden="true">↗</span><strong>{esc(UI[lang]['schedule'])}</strong><small>cal.read.ai/lterra01</small></a>
          </div>
        </div>
      </section>
    </main>
{footer(lang)}
    <script src="{SCRIPT_URL}"></script>
  </body>
</html>
"""


def render_insights_index(lang: str) -> str:
    c = COPY[lang]
    filter_by_cluster = {
        "sbc-contact-centers": "telecom",
        "ai-contact-centers": "ai",
        "bpo-telecom-infrastructure": "cx-bpo",
        "latam-nearshore-cx": "latam",
        "ccaas-latam": "international-growth",
        "international-market-entry": "international-growth",
    }
    cards = "\n".join(
        f"""          <article data-article-slug="{article["slug"]}" data-category="{filter_by_cluster.get(article.get('cluster'), 'all')}">
            <span>{esc(article["category"][lang])}</span>
            <h3>{esc(article["title"][lang])}</h3>
            <p>{esc(article["summary"][lang])}</p>
            <div class="card-meta"><time datetime="{article.get('published', DATE_PUBLISHED)}">{display_date(lang, article.get('published', DATE_PUBLISHED))}</time><span>{esc(article.get('reading', {}).get(lang, ARTICLE_LABELS[lang]['reading']))}</span></div>
            <a href="{article_path(lang, article)}">{esc(UI[lang]["read_article"])}</a>
          </article>"""
        for article in sorted(ARTICLES, key=lambda item: item.get("published", DATE_PUBLISHED), reverse=True)
    )
    filters = "\n".join(
        f'<button type="button" data-filter="{key}" aria-pressed="false">{esc(label)}</button>'
        for key, label in zip(["telecom", "ai", "cx-bpo", "latam", "international-growth"], UI[lang]["filters"])
    )
    topic_links = "\n".join(
        f'<a href="{topic_path(lang, topic["slug"])}">{esc(topic["title"][lang])}</a>'
        for topic in TOPICS
    )
    return f"""<!DOCTYPE html>
<html lang="{META[lang]["lang"]}">
{head(lang, INSIGHTS_META[lang]["title"], INSIGHTS_META[lang]["description"], "insights/", "collection")}
  <body>
{nav(lang, "insights/")}
    <main class="subpage-main">
      <section class="content-section section-reveal is-visible" id="insights" aria-labelledby="insights-title">
        <div class="section-label">Insights</div>
        <div class="section-body">
          <h1 class="subpage-title" id="insights-title">{esc(UI[lang]["insights_heading"])}</h1>
          <p class="article-summary">{esc(UI[lang]["insights_support"])}</p>
          <nav class="topic-directory" aria-label="{esc(UI[lang]['topics'])}">
            <strong>{esc(UI[lang]["topics"])}</strong>
{topic_links}
          </nav>
          <div class="category-filters" aria-label="{esc(UI[lang]['categories'])}">
            <button type="button" data-filter="all" aria-pressed="true">{esc(UI[lang]["all"])}</button>
{filters}
          </div>
          <div class="insight-grid">
{cards}
          </div>
        </div>
      </section>
    </main>
{footer(lang)}
    <script src="{SCRIPT_URL}"></script>
  </body>
</html>
"""


def render_topic(lang: str, topic: dict) -> str:
    articles = [item for slug in topic["articles"] for item in ARTICLES if item["slug"] == slug]
    cards = "\n".join(
        f"""          <article>
            <span>{esc(item["category"][lang])}</span>
            <h3>{esc(item["title"][lang])}</h3>
            <p>{esc(item["summary"][lang])}</p>
            <div class="card-meta"><time datetime="{item.get('published', DATE_PUBLISHED)}">{display_date(lang, item.get('published', DATE_PUBLISHED))}</time><span>{esc(item.get('reading', {}).get(lang, ARTICLE_LABELS[lang]['reading']))}</span></div>
            <a href="{article_path(lang, item)}">{esc(UI[lang]["read_article"])}</a>
          </article>"""
        for item in articles
    )
    themes = "".join(f"<span>{esc(theme)}</span>" for theme in topic["themes"][lang])
    guidance = "".join(
        f"<p>{esc(paragraph)}</p>"
        for paragraph in CLUSTER_GUIDANCE.get(topic["slug"], {}).get(lang, [])
    )
    questions = "".join(
        f'<li>{esc(UI[lang]["question_template"].format(theme=theme))}</li>'
        for theme in topic["themes"][lang]
    )
    path = f"topics/{topic['slug']}/"
    return f"""<!DOCTYPE html>
<html lang="{META[lang]["lang"]}">
{head(lang, f'{topic["title"][lang]} | Luiz Terra', topic["description"][lang], path, "topic", topic)}
  <body>
{nav(lang, path)}
    <main class="subpage-main topic-main">
      <section class="topic-hero section-reveal is-visible">
        <nav class="article-breadcrumb" aria-label="{esc(UI[lang]['breadcrumb'])}"><a href="{lang_url(lang)}">Luiz Terra</a><span aria-hidden="true">/</span><span>{esc(UI[lang]["topics"])}</span></nav>
        <p class="eyebrow">{esc(UI[lang]["topics"])}</p>
        <h1 class="subpage-title">{esc(topic["title"][lang])}</h1>
        <p class="article-summary">{esc(topic["description"][lang])}</p>
      </section>
      <section class="content-section section-reveal is-visible">
        <div class="section-label">{esc(UI[lang]["executive_view"])}</div>
        <div class="section-body">
          <p class="pillar-perspective">{esc(topic["perspective"][lang])}</p>
          <h2>{esc(UI[lang]["topic_themes"])}</h2>
          <div class="chips">{themes}</div>
          <h2>{esc(UI[lang]["decision_framework"])}</h2>
          <div class="topic-guidance">{guidance}</div>
          <h2>{esc(UI[lang]["questions_heading"])}</h2>
          <p>{esc(UI[lang]["questions_intro"])}</p>
          <ul class="topic-questions">{questions}</ul>
        </div>
      </section>
      <section class="content-section section-reveal is-visible">
        <div class="section-label">{esc(UI[lang]["topic_articles"])}</div>
        <div class="section-body">
          <h2>{esc(UI[lang]["topic_articles"])}</h2>
          <div class="insight-grid">{cards}</div>
        </div>
      </section>
    </main>
{footer(lang)}
    <script src="{SCRIPT_URL}"></script>
  </body>
</html>
"""


def render_executive_bio(lang: str) -> str:
    sections = "\n".join(
        f"""        <section>
          <h2>{esc(heading)}</h2>
          {''.join(f'<p>{esc(paragraph)}</p>' for paragraph in paragraphs)}
        </section>"""
        for heading, paragraphs in EXECUTIVE_BIO["sections"][lang]
    )
    priority_slugs = [
        "ai-contact-centers-roi",
        "bpos-evaluate-telecom-infrastructure-partners",
        "brazil-customer-service-outsourcing",
        "latam-bridge-us-cx-global-delivery",
    ]
    priority_articles = [article for slug in priority_slugs for article in ARTICLES if article["slug"] == slug]
    related = "\n".join(
        f"""            <article>
              <span>{esc(item["category"][lang])}</span>
              <h3>{esc(item["title"][lang])}</h3>
              <p>{esc(item["summary"][lang])}</p>
              <a href="{article_path(lang, item)}">{esc(UI[lang]["read_article"])}</a>
            </article>"""
        for item in priority_articles
    )
    return f"""<!DOCTYPE html>
<html lang="{META[lang]["lang"]}">
{head(lang, EXECUTIVE_BIO["title"][lang], EXECUTIVE_BIO["description"][lang], "executive-bio/", "bio")}
  <body>
{nav(lang, "executive-bio/")}
    <main class="subpage-main article-main">
      <article class="article-page executive-bio-page section-reveal is-visible">
        <nav class="article-breadcrumb" aria-label="{esc(UI[lang]['breadcrumb'])}"><a href="{lang_url(lang)}">Luiz Terra</a><span aria-hidden="true">/</span><span>{esc(UI[lang]["bio"])}</span></nav>
        <p class="eyebrow">{esc(UI[lang]["bio"])}</p>
        <h1 class="subpage-title">Luiz Terra</h1>
        <p class="bio-position">{esc(EXECUTIVE_BIO["position"][lang])}</p>
        <div class="bio-actions">
          <a class="button primary" href="mailto:{EMAIL}?subject={quote(UI[lang]['contact_subject'])}">{esc(UI[lang]["strategic_conversation"])}</a>
          <a class="button tertiary" href="/public/luiz-terra-executive-bio.pdf" download>{esc(UI[lang]["download_bio"])}</a>
        </div>
        <div class="article-content bio-content">{sections}</div>
        <section class="related-insights" aria-labelledby="bio-insights-title">
          <h2 id="bio-insights-title">{esc(UI[lang]["insights_heading"])}</h2>
          <p>{esc(UI[lang]["insights_support"])}</p>
          <div class="related-grid">
{related}
          </div>
          <p><a class="article-back" href="{lang_url(lang, 'insights/')}">{esc(UI[lang]["view_all"])}</a></p>
        </section>
      </article>
    </main>
{footer(lang)}
    <script src="{SCRIPT_URL}"></script>
  </body>
</html>
"""


def render_article(lang: str, article: dict) -> str:
    c = COPY[lang]
    labels = ARTICLE_LABELS[lang]
    enhancement = ARTICLE_ENHANCEMENTS[article["slug"]][lang]
    if article.get("sections"):
        body = "\n".join(
            f"          <h2>{esc(heading)}</h2>\n" + "\n".join(f"          <p>{esc(paragraph)}</p>" for paragraph in paragraphs)
            for heading, paragraphs in article["sections"][lang]
        )
    else:
        body = "\n".join(f"          <p>{esc(p)}</p>" for p in article["body"][lang])
    tags = "".join(f"<span>{esc(tag)}</span>" for tag in article_tags(lang, article))
    title = article["title"][lang]
    desc = article["summary"][lang]
    checklist = "\n".join(f"            <li>{esc(item)}</li>" for item in enhancement["checklist"])
    faq = "\n".join(
        f"""          <details>
            <summary>{esc(question)}</summary>
            <p>{esc(answer)}</p>
          </details>"""
        for question, answer in enhancement["faq"]
    )
    related_slugs = article.get("related", [])
    related_articles = [item for slug in related_slugs for item in ARTICLES if item["slug"] == slug][:4]
    if not related_articles:
        related_articles = [item for item in ARTICLES if item["slug"] != article["slug"]][:3]
    topic = TOPIC_BY_SLUG.get(article.get("cluster"))
    cluster_context = ""
    if topic:
        guidance = CLUSTER_GUIDANCE.get(article.get("cluster"), {}).get(lang, [])
        cluster_context = (
            f'<h2>{esc(labels["why"])}</h2>'
            f'<p>{esc(topic["perspective"][lang])}</p>'
            + "".join(f"<p>{esc(paragraph)}</p>" for paragraph in guidance)
        )
    related = "\n".join(
        f"""          <article>
            <span>{esc(item["category"][lang])}</span>
            <h3><a href="{lang_url(lang, f'insights/{item["slug"]}/')}">{esc(item["title"][lang])}</a></h3>
          </article>"""
        for item in related_articles
    )
    return f"""<!DOCTYPE html>
<html lang="{META[lang]["lang"]}">
{head(lang, article.get("seo_title", {}).get(lang, f"{title} | Luiz Terra"), desc, f"insights/{article['slug']}/", "article", article)}
  <body>
{nav(lang, f"insights/{article['slug']}/")}
    <main class="subpage-main article-main">
      <article class="article-page section-reveal is-visible">
        <nav class="article-breadcrumb" aria-label="{esc(UI[lang]['breadcrumb'])}">
          <a href="{lang_url(lang)}">Luiz Terra</a>
          <span aria-hidden="true">/</span>
          <a href="{lang_url(lang, 'insights/')}">{esc(UI[lang]['insights_heading'])}</a>
        </nav>
        <p class="eyebrow">{esc(article["category"][lang])}</p>
        <h1 class="subpage-title">{esc(title)}</h1>
        <p class="article-summary">{esc(desc)}</p>
        <div class="article-meta">
          <span>{esc(UI[lang]["written_by"])} <a href="{lang_url(lang, 'executive-bio/')}">Luiz Terra</a></span>
          <span>{esc(labels["published"])} <time datetime="{article.get('published', DATE_PUBLISHED)}">{display_date(lang, article.get('published', DATE_PUBLISHED))}</time></span>
          <span>{esc(labels["updated"])} <time datetime="{article.get('modified', DATE_MODIFIED)}">{display_date(lang, article.get('modified', DATE_MODIFIED))}</time></span>
          <span>{esc(article.get('reading', {}).get(lang, labels["reading"]))}</span>
        </div>
        <div class="chips article-tags">{tags}</div>
{f'        <p class="topic-link"><a href="{esc(article["source_url"])}" target="_blank" rel="noopener">{esc(UI[lang]["original_edition"])}</a></p>' if article.get("source_url") else ''}
          <div class="article-content">
          {f'<p class="topic-link"><a href="{topic_path(lang, topic["slug"])}">{esc(UI[lang]["explore_topic"])}: {esc(topic["title"][lang])}</a></p>' if topic else ''}
{f'          <p class="article-lead">{esc(article["lead"][lang])}</p>' if article.get("lead") else ''}
{cluster_context}
{body}
          <h2>{esc(labels["checklist"])}</h2>
          <ul class="article-checklist">
{checklist}
          </ul>
{contextual_offer(lang, article)}
          <h2>{esc(labels["next"])}</h2>
          <p>{esc(enhancement["closing"])}</p>
          <p class="article-cta"><a class="button primary" href="mailto:{EMAIL}?subject={quote(UI[lang]['contact_subject'])}">{esc(UI[lang]["strategic_conversation"])}</a></p>
          <h2>{esc(labels["faq"])}</h2>
          <div class="faq-list article-faq">
{faq}
          </div>
        </div>
        <section class="related-insights" aria-labelledby="related-title">
          <h2 id="related-title">{esc(labels["related"])}</h2>
          <div class="related-grid">
{related}
          </div>
        </section>
        <div class="article-actions">
          <a class="article-back" href="{lang_url(lang, 'insights/')}">{esc(c["article_back"])}</a>
          <div class="share-actions" aria-label="{esc(c['share'])}">
            <a class="button secondary share-linkedin" href="https://www.linkedin.com/sharing/share-offsite/?url={canonical(lang, f'insights/{article['slug']}/')}" target="_blank" rel="noopener">in&nbsp; {esc(UI[lang]["share_linkedin"])}</a>
            <button class="button tertiary copy-link" type="button" data-copy-url="{canonical(lang, f'insights/{article['slug']}/')}" data-copy-label="{esc(UI[lang]['copied'])}">↗&nbsp; {esc(UI[lang]["copy_link"])}</button>
          </div>
        </div>
      </article>
    </main>
{footer(lang)}
    <script src="{SCRIPT_URL}"></script>
  </body>
</html>
"""


def ebook_cards(lang: str, books: list[dict], placement: str) -> str:
    c = COLLECTION_COPY[lang]
    cards = []
    for book in books:
        topics = "".join(f"<li>{esc(topic)}</li>" for topic in book["topics"][lang])
        track = TRACK_BY_BOOK.get(book["id"])
        fit = f'<div class="cx-product-fit"><strong>{esc(track["label"][lang])}</strong><br /><a href="{lang_url(lang, GROWTH_PATH)}?topic={track["id"]}" data-cx-resource-link="catalog">{esc(GROWTH_COPY[lang]["preview"])} &#8594;</a></div>' if track else ""
        cards.append(f"""<article class="ebook-product" id="{book['id']}" data-ebook-product data-ebook-id="{book['id']}" data-ebook-title="{esc(book['name'])}" data-hotmart-product-id="{book['hotmart_id']}">
          <img {ebook_cover_attributes(book, placement)} alt="{esc(BOOK_TITLES[book['id']][lang])} - Luiz Terra" width="1254" height="1254" loading="{'eager' if placement == 'catalog' and book['volume'] == 1 else 'lazy'}" />
          <div class="ebook-product-copy"><p class="eyebrow">{esc(c['volume'])} {book['volume']:02d} · PT / EN / ES</p><h2>{esc(BOOK_TITLES[book['id']][lang])}</h2>
          <p>{esc(book['summary'][lang])}</p><p class="ebook-product-facts">{book['pages']} {esc(c['pages'])} · {book['worksheets']} {esc(c['worksheets'])}</p>
          {fit}
          <details><summary>{esc(c['details'])}</summary><ul>{topics}</ul></details>
          <div class="ebook-product-purchase"><strong>{book['price_label']}</strong><a class="button ebook-buy" href="{hotmart_checkout(book['checkout'], placement)}" target="_blank" rel="noopener" data-ebook-checkout="{placement}">{esc(c['buy'])} <span aria-hidden="true">&#8599;</span></a></div></div>
        </article>""")
    return "\n".join(cards)


def render_ebook_catalog(lang: str) -> str:
    c = COLLECTION_COPY[lang]
    return f"""<!DOCTYPE html>
<html lang="{META[lang]['lang']}">
{head(lang, c['title'], c['description'], COLLECTION_PATH, 'ebook_catalog')}
  <body class="ebook-catalog" data-ebook-collection-id="{COLLECTION_ID}">
{nav(lang, COLLECTION_PATH)}
    <main class="ebook-main">
      <section class="ebook-catalog-heading"><div class="ebook-catalog-inner"><p class="eyebrow">{esc(c['label'])}</p><h1>{esc(c['modal_title'])}</h1><p>{esc(c['intro'])}</p><p class="ebook-language">{esc(c['language'])}</p><nav class="commerce-sections" aria-label="{esc(c['label'])}"><a href="#ebooks">eBooks</a><a href="#cx-clube">{esc(CLUB['name'])}</a><a href="#ai-agent">{esc(UI[lang]['ai_agent'])}</a><a href="#consulting">Fiverr</a><a href="{lang_url(lang, BONUS_PATH)}" data-bonus-link="catalog">{esc(BONUS_COPY[lang]['cta'])} &#8594;</a></nav></div></section>
{resource_feature(lang, 'catalog')}
      <section class="ebook-catalog-products" id="ebooks" aria-label="{esc(c['label'])}"><div class="ebook-product-grid">{ebook_cards(lang, EBOOKS, 'catalog')}</div><p class="ebook-catalog-note">{esc(c['note'])}</p></section>
{club_feature(lang)}
{mini_expert_feature(lang, 'catalog')}
{fiverr_feature(lang, 'catalog')}
{bonus_feature(lang)}
    </main>
{footer(lang, promote=False)}
    <script src="{SCRIPT_URL}"></script>
  </body>
</html>
"""


def club_feature(lang: str) -> str:
    c = CLUB_COPY[lang]
    return f"""      <section class="club-feature" id="cx-clube" aria-labelledby="club-title">
        <div class="mini-expert-inner">
          <div><p class="eyebrow">{esc(c['label'])}</p><h2 id="club-title">{esc(CLUB['name'])}</h2>
            <p>{esc(c['summary'])}</p></div>
          <div><p class="mini-expert-price">{CLUB['price_label']} <small>{esc(MINI_EXPERT_COPY[lang]['month'])}</small></p>
            <a class="button primary" href="{CLUB['url']}">{esc(c['cta'])} <span aria-hidden="true">&#8594;</span></a></div>
        </div>
      </section>"""


def mini_expert_feature(lang: str, placement: str) -> str:
    c = MINI_EXPERT_COPY[lang]
    return f"""      <section class="mini-expert-feature" id="ai-agent" aria-labelledby="mini-expert-feature-title" data-mini-expert-product data-mini-expert-id="{MINI_EXPERT['id']}" data-mini-expert-title="{esc(MINI_EXPERT['name'])}" data-hotmart-product-id="{MINI_EXPERT['hotmart_id']}" data-product-placement="{placement}">
        <div class="mini-expert-feature-inner">
          <img src="{MINI_EXPERT['cover']}" alt="{esc(c['heading'])} - Luiz Terra" width="1080" height="1080" loading="lazy" />
          <div><p class="eyebrow">{esc(c['label'])}</p><h2 id="mini-expert-feature-title">{esc(c['heading'])}</h2><p>{esc(c['summary'])}</p>
            <p class="mini-expert-price">{MINI_EXPERT['price_label']} <small>{esc(c['month'])}</small></p>
            <a class="button ebook-buy" href="{lang_url(lang, MINI_EXPERT['path'])}" data-mini-expert-link="{placement}">{esc(c['discover'])} <span aria-hidden="true">&#8594;</span></a>
            <p class="mini-expert-note">{esc(c['feature_note'])}</p>
          </div>
        </div>
      </section>"""


def render_mini_expert(lang: str) -> str:
    c = MINI_EXPERT_COPY[lang]
    benefits = "".join(f'<article><h3>{esc(title)}</h3><p>{esc(text)}</p></article>' for title, text in c["benefits"])
    faq = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in c["faq"])
    checkout = hotmart_checkout(MINI_EXPERT["checkout"], "mini-expert")
    return f"""<!DOCTYPE html>
<html lang="{META[lang]['lang']}">
{head(lang, c['title'], c['description'], MINI_EXPERT['path'], 'mini_expert')}
  <body class="mini-expert-landing" data-mini-expert-id="{MINI_EXPERT['id']}" data-mini-expert-title="{esc(MINI_EXPERT['name'])}" data-hotmart-product-id="{MINI_EXPERT['hotmart_id']}">
{nav(lang, MINI_EXPERT['path'])}
    <main class="ebook-main mini-expert-main">
      <section class="mini-expert-heading" aria-labelledby="mini-expert-title"><div class="mini-expert-inner">
        <p class="eyebrow">{esc(c['label'])}</p><h1 id="mini-expert-title">{esc(c['heading'])}</h1><p>{esc(c['summary'])}</p>
      </div></section>
      <section class="metric-example" aria-labelledby="example-title">
        <div class="mini-expert-inner">
          <div><p class="eyebrow">{esc(c['example'])}</p>
            <h2 id="example-title">{esc(c['question'])}</h2>
            <p>{esc(c['explanation'])}</p><p>{esc(c['next'])}</p>
          </div>
          <div class="metric-calculation">
            <div class="metric-queues">
              <span>{esc(c['queues'][0])}<strong><span id="calls-a">900</span> × 4 min</strong></span>
              <span>{esc(c['queues'][1])}<strong><span id="calls-b">100</span> × 10 min</strong></span>
            </div>
            <input type="range" id="call-mix" min="0" max="1000" step="50" value="900" aria-label="{esc(c['distribution'])}" hidden />
            <div class="metric-result"><label for="handle-time">{esc(c['result'])}</label>
              <output for="call-mix" id="handle-time">4 min 36 s</output></div>
          </div>
        </div>
      </section>
      <section class="mini-expert-offer" aria-label="{esc(c['label'])}"><div class="mini-expert-offer-inner">
        <img src="{MINI_EXPERT['cover']}" alt="{esc(c['heading'])} - Luiz Terra" width="1080" height="1080" fetchpriority="high" />
        <div><p class="mini-expert-price">{MINI_EXPERT['price_label']} <small>{esc(c['month'])}</small></p><p class="mini-expert-language">{esc(c['language'])}</p>
          <a class="button ebook-buy" href="{checkout}" target="_blank" rel="noopener" data-mini-expert-checkout="offer">{esc(c['buy'])} <span aria-hidden="true">&#8599;</span></a>
          <p class="mini-expert-note">{esc(c['terms'])}</p>
        </div>
      </div></section>
{club_feature(lang)}
      <section class="mini-expert-benefits"><div class="mini-expert-inner"><h2>{esc(c['benefits_title'])}</h2><div class="mini-expert-benefit-grid">{benefits}</div></div></section>
      <section class="mini-expert-limits"><div class="mini-expert-inner"><h2>{esc(c['limits_title'])}</h2><p>{esc(c['limits'])}</p><p>{esc(c['privacy'])}</p></div></section>
      <section class="mini-expert-faq"><div class="mini-expert-inner"><h2>{esc(c['faq_title'])}</h2><div class="faq-list ebook-faq">{faq}</div><a class="mini-expert-books" href="{lang_url(lang, COLLECTION_PATH)}">{esc(c['books'])} <span aria-hidden="true">&#8594;</span></a></div></section>
{bonus_feature(lang)}
    </main>
{footer(lang, promote=False)}
    <script src="{SCRIPT_URL}"></script>
  </body>
</html>
"""


def bonus_feature(lang: str) -> str:
    c = BONUS_COPY[lang]
    return f"""      <section class="commerce-bonus" aria-labelledby="commerce-bonus-title"><div class="commerce-inner">
        <p class="eyebrow">{esc(c['label'])}</p><h2 id="commerce-bonus-title">{esc(c['heading'])}</h2><p>{esc(c['summary'])}</p>
        <a class="button ebook-buy" href="{lang_url(lang, BONUS_PATH)}" data-bonus-link="feature">{esc(c['cta'])} <span aria-hidden="true">&#8594;</span></a>
        <p class="commerce-terms">{esc(c['terms'])}</p>
      </div></section>"""


def fiverr_feature(lang: str, placement: str) -> str:
    c = FIVERR_COPY[lang]
    return f"""      <section class="commerce-consulting" id="consulting" aria-labelledby="fiverr-feature-title" data-fiverr-product data-product-placement="{placement}"><div class="commerce-service-inner">
        <img src="{FIVERR['cover']}" width="1280" height="769" alt="{esc(c['heading'])} - Luiz Terra" loading="lazy" />
        <div><p class="eyebrow">{esc(c['label'])}</p><h2 id="fiverr-feature-title">{esc(c['heading'])}</h2><p>{esc(c['summary'])}</p>
        <p class="mini-expert-price">{FIVERR['price_label']} <small>{esc(c['unit'])}</small></p><p class="mini-expert-language">{esc(c['language'])}</p>
        <a class="button ebook-buy" href="{lang_url(lang, FIVERR['path'])}" data-fiverr-link="{placement}">{esc(c['discover'])} <span aria-hidden="true">&#8594;</span></a>
        <p class="commerce-terms">{esc(c['terms'])}</p></div>
      </div></section>"""


def render_consulting(lang: str) -> str:
    c = FIVERR_COPY[lang]
    scope = "".join(f'<article><h3>{esc(title)}</h3><p>{esc(text)}</p></article>' for title, text in c["scope"])
    faq = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in c["faq"])
    return f"""<!DOCTYPE html>
<html lang="{META[lang]['lang']}">
{head(lang, c['title'], c['description'], FIVERR['path'], 'consulting')}
  <body class="consulting-landing mini-expert-landing">
{nav(lang, FIVERR['path'])}
    <main class="ebook-main mini-expert-main">
      <section class="mini-expert-heading"><div class="mini-expert-inner"><p class="eyebrow">{esc(c['label'])}</p><h1>{esc(c['heading'])}</h1><p>{esc(c['summary'])}</p>
        <p class="mini-expert-price">{FIVERR['price_label']} <small>{esc(c['unit'])}</small></p><p class="mini-expert-language">{esc(c['language'])}</p>
        <a class="button ebook-buy" href="{FIVERR['url']}" target="_blank" rel="noopener" data-fiverr-checkout="offer">{esc(c['buy'])} <span aria-hidden="true">&#8599;</span></a><p class="commerce-terms">{esc(c['terms'])}</p>
      </div></section>
      <section class="commerce-report"><div class="commerce-inner"><img src="{FIVERR['cover']}" width="1280" height="769" alt="{esc(c['heading'])} - Luiz Terra" fetchpriority="high" /></div></section>
      <section class="mini-expert-benefits"><div class="mini-expert-inner"><h2>{esc(c['scope_title'])}</h2><div class="mini-expert-benefit-grid">{scope}</div></div></section>
{bonus_feature(lang)}
      <section class="mini-expert-limits"><div class="mini-expert-inner"><h2>{esc(c['limits_title'])}</h2><p>{esc(c['limits'])}</p><p>{esc(c['privacy'])}</p><p>{esc(c['platform'])}</p></div></section>
      <section class="mini-expert-faq"><div class="mini-expert-inner"><h2>{esc(c['faq_title'])}</h2><div class="faq-list ebook-faq">{faq}</div></div></section>
    </main>
{footer(lang, promote=False)}
    <script src="{SCRIPT_URL}"></script>
  </body>
</html>
"""


def render_bonus(lang: str) -> str:
    c = BONUS_COPY[lang]
    origins = "".join(f'<option value="{value}">{esc(label)}</option>' for value, label in c["origins"])
    choices = "".join(f'<label class="bonus-choice"><input type="checkbox" name="title" value="{book["id"]}" data-title-name="{esc(BOOK_TITLES[book["id"]][lang])}" /><img {ebook_cover_attributes(book, "bonus")} alt="" width="1254" height="1254" /><span><strong>{esc(BOOK_TITLES[book["id"]][lang])}</strong><small>PDF · PT / EN / ES</small></span></label>' for book in EBOOKS)
    messages = json.dumps({key: c[key] for key in ("error", "message", "subject", "copied", "copy_error", "pending")}, ensure_ascii=False).replace("<", "\\u003c")
    return f"""<!DOCTYPE html>
<html lang="{META[lang]['lang']}">
{head(lang, c['title'], c['description'], BONUS_PATH, 'bonus')}
  <body class="bonus-landing mini-expert-landing">
{nav(lang, BONUS_PATH)}
    <main class="ebook-main mini-expert-main">
      <section class="mini-expert-heading"><div class="commerce-inner"><p class="eyebrow">{esc(c['label'])}</p><h1>{esc(c['heading'])}</h1><p>{esc(c['summary'])}</p><p class="commerce-terms">{esc(c['terms'])}</p></div></section>
      <section class="bonus-selection"><div class="commerce-inner">
        <form id="bonus-request"><label for="bonus-origin">{esc(c['origin'])}</label><select id="bonus-origin" name="origin">{origins}</select>
          <fieldset><legend>{esc(c['choose'])}</legend><div class="bonus-choices">{choices}</div></fieldset>
          <p class="bonus-count" aria-live="polite">{esc(c['count'])}: <span id="bonus-count">0</span> / 2</p>
          <p id="bonus-error" class="bonus-error" role="alert" hidden></p><button class="button ebook-buy" type="submit">{esc(c['prepare'])} <span aria-hidden="true">&#8594;</span></button>
        </form>
        <p class="commerce-terms">{esc(c['privacy'])}</p><p id="bonus-email-note" class="commerce-channel">{esc(c['email_note'])}</p><p id="bonus-fiverr-note" class="commerce-channel" hidden>{esc(c['fiverr_note'])}</p>
        <div id="bonus-result" class="bonus-result" hidden><h2>{esc(c['result_title'])}</h2><label class="visually-hidden" for="bonus-message">{esc(c['result_title'])}</label><textarea id="bonus-message" rows="6" readonly></textarea>
          <div class="bonus-actions"><button id="bonus-copy" class="button bonus-secondary" type="button">{esc(c['copy'])}</button><a class="button ebook-buy" id="bonus-email" href="mailto:{EMAIL}">{esc(c['email_action'])} <span aria-hidden="true">&#8599;</span></a></div>
          <p id="bonus-status" role="status"></p>
        </div>
        <noscript><p>{esc(c['choose'])}. {esc(c['email_note'])} {esc(c['fiverr_note'])}</p></noscript>
      </div></section>
      <section class="mini-expert-limits"><div class="commerce-inner"><h2>{esc(c['voucher_title'])}</h2><p>{esc(c['voucher_terms'])}</p><a class="mini-expert-books" href="{lang_url(lang, COLLECTION_PATH)}">{esc(c['back'])} <span aria-hidden="true">&#8594;</span></a></div></section>
    </main>
{footer(lang, promote=False)}
    <script id="bonus-copy-data" type="application/json">{messages}</script>
    <script src="{SCRIPT_URL}"></script>
  </body>
</html>
"""


def render_ebook(lang: str) -> str:
    c = EBOOK_COPY[lang]
    facts = "\n".join(f'<div><strong>{esc(value)}</strong><span>{esc(label)}</span></div>' for value, label in c["facts"])
    routines = "\n".join(f'<li><span class="ebook-routine-number" aria-hidden="true">{i:02d}</span><div><h3>{esc(title)}</h3><p>{esc(text)}</p></div></li>' for i, (title, text) in enumerate(c["routines"], 1))
    materials = "\n".join(f'<li><span aria-hidden="true">{i:02d}</span>{esc(title)}</li>' for i, title in enumerate(c["materials"], 1))
    faq = "\n".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in c["faq"])

    def buy(placement: str) -> str:
        return f'<a class="button ebook-buy" href="{hotmart_checkout(EBOOK["checkout"], placement)}" target="_blank" rel="noopener" data-ebook-checkout="{placement}">{esc(c["buy"])} <span aria-hidden="true">&#8599;</span></a>'

    return f"""<!DOCTYPE html>
<html lang="{META[lang]['lang']}">
{head(lang, c['title'], c['description'], EBOOK['path'], 'ebook')}
  <body class="ebook-landing" data-ebook-id="{esc(EBOOK['id'])}" data-ebook-title="{esc(EBOOK['name'])}">
{nav(lang, EBOOK['path'])}
    <main class="ebook-main">
      <section class="ebook-hero" aria-labelledby="ebook-title">
        <div class="ebook-hero-inner">
          <div class="ebook-hero-copy">
            <p class="eyebrow">{esc(c['label'])}</p>
            <h1 id="ebook-title">{esc(BOOK_TITLES[EBOOK['id']][lang])}</h1>
            <p class="ebook-subtitle">{esc(c['subtitle'])}</p>
            <p class="ebook-intro">{esc(c['intro'])}</p>
            <p class="ebook-price">{EBOOK['price_label']} <small>{esc(c['single'])}</small></p>
            <div class="ebook-actions">{buy('hero')}<a class="ebook-contents-link" href="#ebook-contents">{esc(c['contents_link'])} <span aria-hidden="true">&#8595;</span></a></div>
            <p class="ebook-purchase-note">{esc(c['purchase_note'])}</p>
          </div>
          <img class="ebook-cover" {ebook_cover_attributes(EBOOK, 'ebook')} width="1254" height="1254" alt="{esc(BOOK_TITLES[EBOOK['id']][lang])} - Luiz Terra" fetchpriority="high" />
        </div>
      </section>
      <section class="ebook-facts" aria-label="{esc(c['label'])}"><div>{facts}</div></section>
      <section class="ebook-related" aria-labelledby="ebook-related-title"><div class="ebook-catalog-inner"><p class="eyebrow">{esc(COLLECTION_COPY[lang]['modal_title'])}</p><h2 id="ebook-related-title">{esc(COLLECTION_COPY[lang]['related'])}</h2><p>{esc(COLLECTION_COPY[lang]['related_text'])}</p><p class="ebook-language">{esc(COLLECTION_COPY[lang]['language'])}</p></div><div class="ebook-product-grid ebook-product-grid-two">{ebook_cards(lang, EBOOKS[1:], 'related')}</div><p class="ebook-catalog-note">{esc(COLLECTION_COPY[lang]['note'])}</p></section>
      <section class="ebook-section ebook-paper section-reveal" aria-labelledby="ebook-audience-title">
        <div class="ebook-section-inner ebook-audience">
          <p class="eyebrow">{esc(c['audience_label'])}</p>
          <div><h2 id="ebook-audience-title">{esc(c['audience_title'])}</h2><p>{esc(c['audience'])}</p><p class="ebook-note">{esc(c['audience_note'])}</p></div>
        </div>
      </section>
      <section class="ebook-section ebook-paper section-reveal" id="ebook-contents" aria-labelledby="ebook-contents-title">
        <div class="ebook-section-inner"><p class="eyebrow">{esc(c['outline_label'])}</p><h2 id="ebook-contents-title">{esc(c['outline_title'])}</h2><ol class="ebook-routines">{routines}</ol></div>
      </section>
      <section class="ebook-section ebook-materials section-reveal" aria-labelledby="ebook-materials-title">
        <div class="ebook-section-inner"><p class="eyebrow">{esc(c['materials_label'])}</p><h2 id="ebook-materials-title">{esc(c['materials_title'])}</h2><ul class="ebook-worksheets">{materials}</ul><p class="ebook-materials-note">{esc(c['materials_note'])}</p></div>
      </section>
      <section class="ebook-section ebook-paper section-reveal" aria-labelledby="ebook-author-title">
        <div class="ebook-section-inner ebook-author">
          <img src="/public/images/luiz-terra-executive-320.webp" alt="Luiz Terra" width="320" height="320" loading="lazy" />
          <div><p class="eyebrow">{esc(c['author_label'])}</p><h2 id="ebook-author-title">Luiz Terra</h2><p>{esc(c['author'])}</p><a href="{lang_url(lang, 'executive-bio/')}" class="ebook-text-link">{esc(c['bio'])} <span aria-hidden="true">&#8594;</span></a></div>
        </div>
      </section>
      <section class="ebook-section ebook-paper section-reveal" aria-labelledby="ebook-faq-title"><div class="ebook-section-inner"><h2 id="ebook-faq-title">{esc(c['faq_title'])}</h2><div class="faq-list ebook-faq">{faq}</div></div></section>
      <section class="ebook-section ebook-final section-reveal" aria-labelledby="ebook-final-title"><div class="ebook-section-inner"><p class="eyebrow">{esc(BOOK_TITLES[EBOOK['id']][lang])}</p><h2 id="ebook-final-title">{esc(c['final_title'])}</h2><p>{esc(c['final_text'])}</p><p class="ebook-price">{EBOOK['price_label']} <small>{esc(c['single'])}</small></p>{buy('final')}<p class="ebook-purchase-note">{esc(c['purchase_note'])}</p></div></section>
    </main>
{footer(lang, promote=False)}
    <script src="{SCRIPT_URL}"></script>
  </body>
</html>
"""


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def build_pages() -> None:
    write(ROOT / "integrations" / "hotmart-ga4" / "products.json", json.dumps([
        {key: book[key] for key in ("id", "hotmart_id", "name")} for book in EBOOKS
    ], ensure_ascii=False, indent=2) + "\n")
    write(ROOT / "index.html", render_home("en"))
    write(ROOT / "en" / "index.html", render_home("en"))
    write(ROOT / "pt" / "index.html", render_home("pt"))
    write(ROOT / "es" / "index.html", render_home("es"))
    for lang in ("en", "pt", "es"):
        write(ROOT / META[lang]["path"] / GROWTH_PATH / "index.html", render_resource(lang))
        write(ROOT / META[lang]["path"] / COLLECTION_PATH / "index.html", render_ebook_catalog(lang))
        write(ROOT / META[lang]["path"] / MINI_EXPERT["path"] / "index.html", render_mini_expert(lang))
        write(ROOT / META[lang]["path"] / FIVERR["path"] / "index.html", render_consulting(lang))
        write(ROOT / META[lang]["path"] / BONUS_PATH / "index.html", render_bonus(lang))
        write(ROOT / META[lang]["path"] / EBOOK["path"] / "index.html", render_ebook(lang))
        write(ROOT / META[lang]["path"] / "executive-bio" / "index.html", render_executive_bio(lang))
        write(ROOT / META[lang]["path"] / "insights" / "index.html", render_insights_index(lang))
        for article in ARTICLES:
            write(ROOT / META[lang]["path"] / "insights" / article["slug"] / "index.html", render_article(lang, article))
        for topic in TOPICS:
            write(ROOT / META[lang]["path"] / "topics" / topic["slug"] / "index.html", render_topic(lang, topic))


def build_sitemap() -> None:
    pages: list[tuple[str, str]] = [("en", ""), ("pt", ""), ("es", "")]
    for lang in ("en", "pt", "es"):
        pages.append((lang, GROWTH_PATH))
        pages.append((lang, COLLECTION_PATH))
        pages.append((lang, MINI_EXPERT["path"]))
        pages.append((lang, FIVERR["path"]))
        pages.append((lang, BONUS_PATH))
        pages.append((lang, EBOOK["path"]))
        pages.append((lang, "executive-bio/"))
        pages.append((lang, "insights/"))
        for article in ARTICLES:
            pages.append((lang, f"insights/{article['slug']}/"))
        for topic in TOPICS:
            pages.append((lang, f"topics/{topic['slug']}/"))

    def sitemap_url(lang: str, path: str) -> str:
        updated = DATE_MODIFIED
        if path == COLLECTION_PATH:
            updated = max(GROWTH_MODIFIED, MINI_EXPERT["modified"])
        elif path == GROWTH_PATH:
            updated = GROWTH_MODIFIED
        elif path == MINI_EXPERT["path"]:
            updated = MINI_EXPERT["modified"]
        elif path in (FIVERR["path"], BONUS_PATH):
            updated = FIVERR["modified"]
        elif path == EBOOK["path"]:
            updated = SEO_MODIFIED
        elif path.startswith("insights/") and path != "insights/":
            slug = path.removeprefix("insights/").rstrip("/")
            updated = next(item.get("modified", DATE_MODIFIED) for item in ARTICLES if item["slug"] == slug)
        elif path == "insights/" or path.startswith("topics/") or path == "":
            relevant = [item for item in ARTICLES if not path.startswith("topics/") or item.get("cluster") == path.removeprefix("topics/").rstrip("/")]
            updated = max([DATE_MODIFIED] + [item.get("modified", DATE_MODIFIED) for item in relevant])
            if path == "":
                updated = max(updated, GROWTH_MODIFIED, MINI_EXPERT["modified"], *(book["modified"] for book in EBOOKS))
        alternates = "\n".join(
            f'    <xhtml:link rel="alternate" hreflang="{code}" href="{BASE_URL}{lang_url(target, path)}" />'
            for code, target in [("en", "en"), ("pt-BR", "pt"), ("es", "es")]
        )
        x_default = f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE_URL}{lang_url("en", path)}" />'
        priority = "1.0" if path == "" and lang == "en" else "0.8"
        image = (
            f"""
    <image:image>
      <image:loc>{BASE_URL}/public/images/luiz-terra-executive.jpg</image:loc>
      <image:title>Luiz Terra, International Sales Executive</image:title>
    </image:image>"""
            if path == ""
            else ""
        )
        return f"""  <url>
    <loc>{canonical(lang, path)}</loc>
    <lastmod>{updated}</lastmod>
{alternates}
{x_default}
    <priority>{priority}</priority>{image}
  </url>"""

    urls = "\n".join(sitemap_url(lang, path) for lang, path in pages)
    write(
        ROOT / "sitemap.xml",
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml"\n'
        '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        f"{urls}\n"
        "</urlset>\n",
    )


def build_discovery_files() -> None:
    def rss_date(iso_date: str) -> str:
        return datetime.strptime(iso_date, "%Y-%m-%d").strftime("%a, %d %b %Y 12:00:00 -0300")

    items = "\n".join(
        f"""    <item>
      <title>{esc(article["title"]["en"])}</title>
      <link>{canonical("en", f'insights/{article["slug"]}/')}</link>
      <guid isPermaLink="true">{canonical("en", f'insights/{article["slug"]}/')}</guid>
      <description>{esc(article["summary"]["en"])}</description>
      <pubDate>{rss_date(article.get("published", DATE_PUBLISHED))}</pubDate>
      <category>{esc(article["category"]["en"])}</category>
    </item>"""
        for article in ARTICLES
    )
    write(
        ROOT / "feed.xml",
        f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Luiz Terra Insights</title>
    <link>{BASE_URL}/insights/</link>
    <description>Practical perspectives on international sales, telecom, CX, BPO, CCaaS, SBC and AI-powered contact center operations.</description>
    <language>en</language>
    <lastBuildDate>{rss_date(max([DATE_MODIFIED] + [article.get("modified", DATE_MODIFIED) for article in ARTICLES]))}</lastBuildDate>
{items}
  </channel>
</rss>
""",
    )
    article_links = "\n".join(
        f"- [{article['title']['en']}]({canonical('en', f'insights/{article['slug']}/')}): {article['summary']['en']}"
        for article in ARTICLES
    )
    topic_links = "\n".join(
        f"- [{topic['title']['en']}]({canonical('en', f'topics/{topic['slug']}/')}): {topic['description']['en']}"
        for topic in TOPICS
    )
    write(
        ROOT / "llms.txt",
        f"""# Luiz Terra

> Official professional website of Luiz Terra, Head of International Sales at Khomp and an international sales executive with more than 28 years of experience in telecommunications, IT, CX, BPO, contact centers and AI-powered communications.

## Canonical profiles

- Website: {BASE_URL}/
- Portuguese: {BASE_URL}/pt/
- Spanish: {BASE_URL}/es/
- LinkedIn: {LINKEDIN}
- Executive Bio: {BASE_URL}/executive-bio/

## Areas of expertise

- International sales and market entry
- Strategic partnerships and channel development
- Telecom infrastructure, SBC, VoIP and SIP
- Contact Center as a Service, CX and BPO technology
- AI-powered Answering Machine Detection and contact center AI
- LATAM, North America, Europe and Africa

## Insights

{article_links}

## eBook

- [CX in Practice eBooks]({BASE_URL}/{COLLECTION_PATH}): {len(EBOOKS)} independently sold titles at R$ 9.99 each. Every title includes complete Portuguese, English and Spanish PDFs. CX in Operations has 27 pages per edition; all other released titles have 25 pages per edition. Topics include service routines, metrics, quality and feedback, responsible AI pilots, voice and telecom, and consultative selling. Sold through Hotmart, not public downloads.

## Mini Expert

- [Mini Expert de Indicadores de Atendimento]({BASE_URL}/pt/{MINI_EXPERT['path']}): An independent Portuguese-language AI assistant subscription for customer service supervisors and coordinators. Individual access through Hotmart, R$ 199.90 per month until cancelled, 7-day refund period under the offer terms. Not an eBook, human consulting or automatic system integration. AI responses require verification. Only authorised aggregated or anonymised data should be shared.

## Consulting and welcome bonus

- [Customer service KPI consulting]({BASE_URL}/{FIVERR['path']}): AI-assisted analysis reviewed by Luiz Terra, ordered and delivered on Fiverr. One aggregated Excel or CSV file, one operation and channel, up to two comparable periods and ten KPIs. Brazilian Portuguese PDF, five-day delivery after complete requirements, one in-scope revision. Base US$ 50, subject to Fiverr checkout fees and conversion. No guaranteed results or agent access.
- [Choose two bonus eBooks]({BASE_URL}/{BONUS_PATH}): An approved AI Agent or Fiverr consulting purchase grants any two of the {len(EBOOKS)} released eBook titles, once per customer across both services, not per renewal. Manual verification and delivery. Fiverr customers use their order messages and receive files on Fiverr. Private courtesy vouchers are single-use, valid for 30 days and manually redeemed; not Hotmart checkout coupons. Codes and paid PDFs are not public.

## Topic pages

{topic_links}
""",
    )
    write(ROOT / "a7e3c91d5b604f2e8c739d10ab42e6f5.txt", "a7e3c91d5b604f2e8c739d10ab42e6f5\n")


def load_font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font, width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        test = f"{current} {word}".strip()
        if draw.textbbox((0, 0), test, font=font)[2] <= width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def build_og_image() -> None:
    PUBLIC.mkdir(exist_ok=True)
    image = Image.new("RGB", (1200, 630), "#0F1117")
    draw = ImageDraw.Draw(image)
    teal = "#00C8C8"
    text = "#E8EDF2"
    muted = "#AAB6C4"
    divider = "#1E2530"
    draw.rectangle((72, 92, 1128, 538), outline=divider, width=2)
    if PHOTO.exists():
        photo = Image.open(PHOTO).convert("RGB")
        side = min(photo.size)
        left = (photo.width - side) // 2
        top = max(0, (photo.height - side) // 3)
        photo = photo.crop((left, top, left + side, top + side)).resize((250, 250))
        image.paste(photo, (92, 132))
        draw.rectangle((92, 132, 342, 382), outline=teal, width=4)
        text_x = 390
    else:
        draw.rectangle((92, 112, 250, 270), outline=teal, width=5)
        draw.text((171, 178), "LT", fill=teal, font=load_font(58, True), anchor="mm")
        text_x = 300
    draw.text((text_x, 128), "LUIZ TERRA", fill=teal, font=load_font(34, True))
    title_font = load_font(58, True)
    y = 206
    for line in wrap_text(draw, "International Sales Executive in Telecom, CX, BPO & AI", title_font, 760):
        draw.text((text_x, y), line, fill=text, font=title_font)
        y += 66
    draw.text((text_x, 394), "Strategic Partnerships · Market Entry · Telecom Infrastructure", fill=muted, font=load_font(26))
    draw.text((92, 486), "LATAM · North America · Europe · Africa", fill=teal, font=load_font(24, True))
    image.save(PUBLIC / "og-image.png")


def build_article_og_images() -> None:
    output = PUBLIC / "og"
    output.mkdir(parents=True, exist_ok=True)
    for article in ARTICLES:
        image = Image.new("RGB", (1200, 630), "#0F1117")
        draw = ImageDraw.Draw(image)
        draw.rectangle((60, 60, 1140, 570), outline="#1E3440", width=2)
        draw.rectangle((60, 60, 74, 570), fill="#00C8C8")
        draw.text((112, 106), article["category"]["en"].upper(), fill="#00C8C8", font=load_font(24, True))
        title_font = load_font(50, True)
        y = 168
        for line in wrap_text(draw, article["title"]["en"], title_font, 930)[:5]:
            draw.text((112, y), line, fill="#E8EDF2", font=title_font)
            y += 60
        draw.line((112, 488, 1088, 488), fill="#26323E", width=2)
        draw.text((112, 514), "LUIZ TERRA", fill="#E8EDF2", font=load_font(24, True))
        draw.text((1088, 514), "TELECOM · CX · BPO · AI", fill="#AAB6C4", font=load_font(20), anchor="ra")
        image.save(output / f"{article['slug']}.png", optimize=True)


def build_web_images() -> None:
    if not PHOTO.exists():
        return
    with Image.open(PHOTO) as source:
        image = source.convert("RGB")
        for size in (320, 520):
            resized = image.resize((size, size), Image.Resampling.LANCZOS)
            resized.save(IMAGES / f"luiz-terra-executive-{size}.webp", "WEBP", quality=84, method=6)


def build_pdf() -> None:
    PUBLIC.mkdir(exist_ok=True)
    pdf_path = PUBLIC / "luiz-terra-executive-bio.pdf"
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        rightMargin=0.55 * inch,
        leftMargin=0.55 * inch,
        topMargin=0.48 * inch,
        bottomMargin=0.42 * inch,
    )
    styles = {
        "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=colors.HexColor("#0F1117"), spaceAfter=4),
        "subtitle": ParagraphStyle("subtitle", fontName="Helvetica-Bold", fontSize=13, leading=16, textColor=colors.HexColor("#007C7C"), spaceAfter=10),
        "body": ParagraphStyle("body", fontName="Helvetica", fontSize=8.6, leading=11.3, textColor=colors.HexColor("#1E2530"), spaceAfter=5),
        "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=9.8, leading=12, textColor=colors.HexColor("#007C7C"), spaceBefore=6, spaceAfter=4),
        "small": ParagraphStyle("small", fontName="Helvetica", fontSize=8.2, leading=10, textColor=colors.HexColor("#334155")),
    }
    story = [
        Paragraph("Luiz Terra", styles["title"]),
        Paragraph("International Sales Executive in Telecom, CX, BPO & AI", styles["subtitle"]),
        Paragraph(f'<b>Location:</b> São Paulo, Brazil &nbsp;&nbsp;|&nbsp;&nbsp; <b>Contact:</b> <link href="mailto:{EMAIL}" color="#007C7C">{EMAIL}</link>', styles["small"]),
        Spacer(1, 0.09 * inch),
        Paragraph("Executive Summary", styles["section"]),
        Paragraph(
            "Luiz Terra is an international sales executive with 28+ years of experience across Telecom, IT, Customer Experience, Contact Center, BPO and AI-powered communication solutions. He helps technology companies, telecom providers and contact center ecosystems expand internationally through strategic partnerships, enterprise sales and market-entry execution.",
            styles["body"],
        ),
    ]
    expertise = [
        "International Sales & Revenue Growth",
        "Strategic Partnerships",
        "Telecom Infrastructure",
        "SBC, VoIP/SIP and Cloud Communications",
        "CCaaS, CX and BPO Technology Ecosystems",
        "AI-powered Answering Machine Detection",
        "Market Entry across LATAM, North America, Europe and Africa",
    ]
    impact = [
        "28+ years of executive and commercial experience",
        "Business exposure across LATAM, North America, Europe and Africa",
        "Experience with telecom operators, BPOs, CCaaS vendors, contact center platforms and technology partners",
        "Participation in complex international telecom and customer-care technology projects",
        "Track record in partner-led growth, enterprise sales and market expansion",
    ]
    table_data = [
        [Paragraph("Areas of Expertise", styles["section"]), Paragraph("Business Impact", styles["section"])],
        [
            Paragraph("<br/>".join(f"• {item}" for item in expertise), styles["body"]),
            Paragraph("<br/>".join(f"• {item}" for item in impact), styles["body"]),
        ],
    ]
    table = Table(table_data, colWidths=[3.35 * inch, 3.35 * inch])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
                ("BOX", (0, 0), (-1, -1), 0.75, colors.HexColor("#D8E2EA")),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D8E2EA")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    story.extend([table, Spacer(1, 0.08 * inch)])
    story.extend(
        [
            Paragraph("Current Role", styles["section"]),
            Paragraph("Head of International Sales at Khomp", styles["body"]),
            Paragraph("Professional Focus", styles["section"]),
            Paragraph(
                "Strategic partnerships, market-entry conversations, speaking opportunities and executive networking across Telecom, CX, BPO, Contact Center, CCaaS, SBC and AI.",
                styles["body"],
            ),
            Spacer(1, 0.12 * inch),
            Paragraph(f'<link href="{BASE_URL}" color="#007C7C">www.luizterra.com.br</link> | <link href="mailto:{EMAIL}" color="#007C7C">{EMAIL}</link>', styles["small"]),
        ]
    )
    def set_pdf_metadata(canvas, _doc) -> None:
        canvas.setTitle("Luiz Terra | International Sales Executive in Telecom, CX, BPO & AI")
        canvas.setAuthor("Luiz Terra")
        canvas.setSubject("Executive biography covering international sales, telecom, CX, BPO, CCaaS, SBC and AI.")
        canvas.setKeywords("Luiz Terra, international sales, telecom, CX, BPO, CCaaS, SBC, AI")

    doc.build(story, onFirstPage=set_pdf_metadata, onLaterPages=set_pdf_metadata)


def build_readme() -> None:
    write(
        ROOT / "README.md",
        f"""# Luiz Terra Executive Website

Static executive website for Luiz Terra, published with GitHub Pages.

## Current Positioning

International Sales Executive in Telecom, CX, BPO and AI, focused on strategic partnerships, market-entry conversations, speaking opportunities and executive networking across LATAM, North America, Europe and Africa.

## Routes

- `/` - English home and x-default
- `/en/` - English version
- `/pt/` - Portuguese version
- `/es/` - Spanish version
- `/insights/`, `/pt/insights/`, `/es/insights/`
- Localized article pages under each insights route
- `/executive-bio/`, `/pt/executive-bio/`, `/es/executive-bio/`
- Six localized topic clusters under `/topics/`, `/pt/topics/` and `/es/topics/`

## Assets

- `public/luiz-terra-executive-bio.pdf`
- `public/og-image.png`
- Article-specific social images under `public/og/`
- `public/favicon.svg`

## Search Discovery

- Canonical and hreflang metadata for English, Brazilian Portuguese and Spanish
- ProfilePage, Person, BlogPosting, BreadcrumbList and FAQPage structured data
- `sitemap.xml` with canonical localized URLs and image discovery
- `feed.xml` for article discovery
- `llms.txt` for AI search and answer-engine context
- IndexNow key file for search-engine notifications

## Editorial Note

The initial authority collection was developed editorially for the requested search topics. New newsletter editions are synchronized only after public publication is confirmed on LinkedIn, with a visible original-edition link and editorial versions in English, Portuguese and Spanish. Confirmed editions incorporated through this flow: The New CX Stack (16 October 2026), Voice AI Needs Telecom Discipline (23 October 2026), Global CX Must Be Locally Intelligent (30 October 2026) and Context Is the New Contact Center Infrastructure (6 November 2026). Earlier LinkedIn post texts are not assumed to be newsletter editions.

## eBook Storefront

- Collection: `/ebooks/`, `/pt/ebooks/`, `/es/ebooks/`, with {len(EBOOKS)} independently sold titles from `tools/ebook_catalog.py`.
- Additional titles and release receipts: `tools/ebook_launches.py`. Drafts are excluded from sale links, bonus choices and the financial allowlist until author release approval, Hotmart terms, delivery, active sales and checkout are verified.
- Sales pages: `/ebooks/cx-na-operacao/`, `/pt/ebooks/cx-na-operacao/`, `/es/ebooks/cx-na-operacao/`.
- Every existing product includes Portuguese, English and Spanish PDFs at the unchanged R$ 9.99 price. The original Portuguese files were preserved; the six translated files were added and read back from Hotmart on 29 October 2026.
- First-book detailed copy: `tools/ebook_content.py`; catalog facts, copy and Hotmart IDs: `tools/ebook_catalog.py`. Rebuild with `tools/build_static_site.py`.
- The public site contains promotional images only. Do not add the paid PDF or editable manuscript to this repository.
- GA4 `G-68E95X4DZT` receives `ebook_landing_view`, `ebook_catalog_view`, `ebook_product_view`, `ebook_landing_click` and `ebook_checkout_click`. Product interactions supply their own ID and title; collection exposure supplies only the collection ID. These are not paid purchases. Localhost does not send Analytics events.
- Authenticated server-side purchase/refund receiver: `integrations/hotmart-ga4/`. Deployment, secrets, validation and financial limitations are documented there; code availability alone does not mean it is activated. See `docs/EBOOK_ANALYTICS.md` and `docs/GA4_REPORTS.md` for reporting definitions.
- Verified checkout links and promotional covers are in the catalog. Recheck Hotmart before changing price, refund period or delivery claims. Paid files must remain outside this public repository.

## Mini Expert

- Independent AI assistant subscription: `/mini-expert/indicadores-de-atendimento/`, `/pt/mini-expert/indicadores-de-atendimento/`, `/es/mini-expert/indicadores-de-atendimento/`.
- Canonical offer and localized copy: `tools/mini_expert_content.py`. Verified on 27 October 2026: Hotmart product `8822826`, active sales, individual monthly plan at R$ 199.90 until cancelled, 7-day refund period.
- The service is in Portuguese, accessed through Hotmart. It is not an eBook, is not included with an eBook purchase and does not include human consulting or automatic integrations. AI responses require verification; submit only authorised aggregated or anonymised data.
- Featured on the home pages and eBook collection; linked from every footer. Public promotional cover only; no private agent instructions or knowledge files are published.
- The first-session dialog and sticky footer announcement on the home and editorial pages both lead to the localized Mini Expert page. Blocked session storage disables the dialog, not the announcement.
- `mini_expert_introduction_view` and `mini_expert_site_continue` measure the introduction separately from the eBook catalog. `mini_expert_landing_click` identifies the dialog or announcement by placement.
- GA4 intent events use `mini_expert_landing_view`, `mini_expert_product_view`, `mini_expert_landing_click` and `mini_expert_checkout_click`, separate from `ebook_*`. No purchase is emitted by the website. The financial allowlist follows released eBooks only; subscription purchases and renewals are not yet connected to GA4.
- Rebuild with `tools/build_static_site.py`. Rollback this addition through a dedicated Git revert and republish GitHub Pages; do not delete financial events or change the existing receiver.

## Consulting and Manual Bonuses

- Localized Fiverr landing pages use `/consultoria/indicadores-de-atendimento/` with `/pt/` and `/es/` variants. Public offer and scope are in `tools/commerce_content.py`.
- The service uses one aggregated file, one operation/channel, two comparable periods, up to ten KPIs, a Portuguese PDF, five-day delivery and one in-scope revision. Ordering, payment and delivery stay on Fiverr.
- `/bonus/`, `/pt/bonus/` and `/es/bonus/` prepare a choice of exactly two titles. A prepared message is neither sent nor approved. No paid file is exposed by the website.
- First approved AI Agent or Fiverr consulting purchase: two chosen titles once per customer across services, not per renewal. Each title includes three language PDFs. Fiverr redemption remains in the paid order's messages.
- `tools/voucher_registry.py` manages private 30-day, single-use manual grants outside Git. It does not verify payments, automatically deliver files or emit purchase events. See `docs/BONUS_OPERATIONS.md` for the operator workflow.
- `fiverr_*` and `bonus_*` events measure intent only, without voucher codes, buyer details, order IDs, purchase or revenue. The financial receiver's eBook allowlist follows only released catalogue IDs; service purchases remain separate.

## Manual Checks

- Validate social preview with LinkedIn Post Inspector and WhatsApp after cache propagation.
- Validate structured data after deployment with Google Rich Results Test.
""",
    )


def main() -> None:
    build_web_images()
    build_pages()
    build_sitemap()
    build_discovery_files()
    build_og_image()
    build_article_og_images()
    build_pdf()
    build_readme()


if __name__ == "__main__":
    main()
