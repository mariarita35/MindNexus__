from datetime import datetime
import flet as ft

# MindNexus — Loja Geek, Ciência, Física, Pelúcias, Livros e Acessórios
# Compatível com a estrutura atual do Flet (ft.run / ft.Colors / ft.Icons).

DARK_THEME = {
    "bg": "#0B0814",
    "sidebar": "#100C1B",
    "panel": "#191329",
    "panel_2": "#211936",
    "card_img_bg": "#120E1D",
    "hero_bg": "#211333",
    "hero_border": "#4A2A70",
    "purple": "#8B4DE8",
    "lilac": "#C7A6FF",
    "white": "#FFFFFF",
    "muted": "#E5DDF5",
    "border": "#35264D",
    "btn_text": "#FFFFFF",
}

LIGHT_THEME = {
    "bg": "#EFE8FF",
    "sidebar": "#E2D6FF",
    "panel": "#D7C6FF",
    "panel_2": "#C9B3FC",
    "card_img_bg": "#E6DAFF",
    "hero_bg": "#CBB6FF",
    "hero_border": "#7E4AE0",
    "purple": "#6D35D6",
    "lilac": "#000000",
    "white": "#000000",
    "muted": "#000000",
    "border": "#9A77E8",
    "btn_text": "#FFFFFF",
}

AVATAR_OPTIONS = [
    ("cosmos", ft.Icons.STAR, "Cosmos"),
    ("science", ft.Icons.SCIENCE, "Ciência"),
    ("books", ft.Icons.BOOK, "Livros"),
    ("geek", ft.Icons.SPORTS_ESPORTS, "Geek"),
    ("night", ft.Icons.NIGHTLIGHT_ROUND, "Noturno"),
    ("astro", ft.Icons.PUBLIC, "Astronomia"),
]

PAYMENT_METHODS = [
    ("Pix", ft.Icons.PIX, "Aprovação imediata • 5% de desconto"),
    ("Cartão de Crédito", ft.Icons.CREDIT_CARD, "Parcelamento em até 6x sem juros"),
    ("Cartão de Débito", ft.Icons.PAYMENT, "Débito à vista com confirmação rápida"),
    ("Boleto Bancário", ft.Icons.RECEIPT_LONG, "Vencimento em até 3 dias úteis"),
]

PRODUCTS = [
    {"name": "O Marciano", "description": "Sobrevivência e ciência em Marte.",
     "detail": "Andy Weir", "category": "Livros",
     "price": 49.90, "image": "o_marciano.png"},
    {"name": "1984", "description": "Romance distópico icônico e reflexivo.",
     "detail": "George Orwell", "category": "Livros",
     "price": 39.90, "image": "1984.png"},
    {"name": "Sherlock Holmes", "description": "Mistérios e dedução investigativa.",
     "detail": "Arthur Conan Doyle", "category": "Livros",
     "price": 42.90, "image": "sherlock_holmes.png"},
    {"name": "Neuromancer", "description": "Obra clássica do cyberpunk.",
     "detail": "William Gibson", "category": "Livros",
     "price": 54.90, "image": "neuromancer.png"},
    {"name": "Fundação", "description": "Saga espacial de impérios galácticos.",
     "detail": "Isaac Asimov", "category": "Livros",
     "price": 52.90, "image": "fundacao.png"},
    {"name": "Crime e Castigo", "description": "Clássico psicológico sobre culpa, moral e redenção.",
     "detail": "Fiódor Dostoiévski", "category": "Livros",
     "price": 64.90, "image": "crime_e_castigo.png"},
    {"name": "Noites Brancas", "description": "Romance poético sobre solidão e encontros fugazes.",
     "detail": "Fiódor Dostoiévski", "category": "Livros",
     "price": 36.90, "image": "noites_brancas.png"},
    {"name": "O Corvo e Outros Contos", "description": "Histórias sombrias de mistério, terror e melancolia.",
     "detail": "Edgar Allan Poe", "category": "Livros",
     "price": 44.90, "image": "o_corvo_poe.png"},
    {"name": "Não Mais Humano", "description": "Clássico intenso sobre alienação e identidade humana.",
     "detail": "Osamu Dazai", "category": "Livros",
     "price": 48.90, "image": "nao_mais_humano.png"},
    {"name": "A Metamorfose", "description": "Novela surrealista sobre isolamento e absurdo.",
     "detail": "Franz Kafka", "category": "Livros",
     "price": 34.90, "image": "a_metamorfose.png"},
    {"name": "A Hora da Estrela", "description": "Obra marcante sobre existência, silêncio e sensibilidade.",
     "detail": "Clarice Lispector", "category": "Livros",
     "price": 39.90, "image": "a_hora_da_estrela.png"},

    
    {"name": "Brinquedo Sistema Solar", "description": "Mini briquedo dos planetas.",
     "detail": "Modelo educativo", "category": "Ciência",
     "price": 79.90, "image": "brinquedo_sistema_solar.png"},
    {"name": "Globo Terrestre", "description": "Mapa geográfico para estudo e mesa.",
     "detail": "Geografia e ciência", "category": "Ciência",
     "price": 69.90, "image": "globo_terrestre.png"},
    {"name": "Microscópio", "description": "Observação de detalhes microscópicos.",
     "detail": "Exploração óptica", "category": "Ciência",
     "price": 94.90, "image": "microscopio.png"},

    
    {"name": "Prisma Óptico", "description": "Decompõe a luz branca em cores do espectro.",
     "detail": "Óptica • Equipamento físico", "category": "Física",
     "price": 34.90, "image": "prisma_optico.png"},
    {"name": "Telescópio", "description": "Equipamento físico para observar a Lua.",
     "detail": "Astronomia • Equipamento físico", "category": "Física",
     "price": 249.90, "image": "telescopio.png"},
    {"name": "Kit Arduino & Sensores", "description": "Equipamento físico para circuitos e robótica.",
     "detail": "Eletrônica • Equipamento físico", "category": "Física",
     "price": 179.90, "image": "kit_arduino_sensores.png"},
    {"name": "Bússola de Precisão", "description": "Equipamento físico de orientação magnética.",
     "detail": "Magnetismo • Equipamento físico", "category": "Física",
     "price": 58.90, "image": "bussola_precisao.png"},
    {"name": "Lupa Científica com LED", "description": "Equipamento físico com iluminação auxiliar.",
     "detail": "Inspeção • Equipamento físico", "category": "Física",
     "price": 46.90, "image": "lupa_led.png"},

    {"name": "Caneca NASA", "description": "Caneca temática da Nasa.",
     "detail": "Coleção Ciência", "category": "Geek",
     "price": 39.90, "image": "caneca_nasa.png"},
    {"name": "Caneca Sailor Moon", "description": "Caneca temática da Sailor Moon.",
      "detail": "Coleção Ciência", "category": "Geek",
      "price": 39.90, "image": "caneca_sailormoon.png"},
    {"name": "Kit caneca Hora de Aventura", "description": "Caneca temática dos personagens de Hora de Aventura.",
      "detail": "Kit", "category": "Geek",
      "price": 89.90, "image": "caneca_desenho.png"},   
    {"name": "Kit caneca Pokemoon", "description": "Caneca temática dos personagens de Pokemoon.",
      "detail": "Kit", "category": "Geek",
      "price": 39.90, "image": "caneca_pokemoons.png"},   
    {"name": "Camiseta NASA", "description": "Camiseta de algodão com a logo da Nasa.",
     "detail": "Estilo espacial", "category": "Geek",
     "price": 79.90, "image": "camiseta_nasa.png"},
    {"name": "Camiseta do Asa Noturno", "description": "Camiseta de algodão com a estampa do Asa Noturno.",
     "detail": "Bem versátil", "category": "Geek",
     "price": 59.90, "image": "camiseta_asa_noturno.png"},    
    {"name": "Camiseta Estética Japonesa", "description": "Camiseta de algodão.",
     "detail": "Estilo aesthetic", "category": "Geek",
     "price": 79.90, "image": "camiseta_aesthetic.png"},
    {"name": "Camiseta Kibby", "description": "Camiseta de algodão.",
     "detail": "Estilo fofo", "category": "Geek",
     "price": 79.90, "image": "camiseta_kibby.png"},
    {"name": "Camiseta Tomioka", "description": "Camiseta de algodão.",
     "detail": "Estilo anime", "category": "Geek",
     "price": 79.90, "image": "camiseta_tomioka.png"},
    {"name": "Luminária do Batman", "description": "Luz ambiente temática para o quarto.",
     "detail": "Decoração geek", "category": "Geek",
     "price": 89.90, "image": "luminaria_batman.png"},
     {"name": "Luminária do Knight", "description": "Luz ambiente temática para o quarto.",
     "detail": "Decoração geek", "category": "Geek",
     "price": 89.90, "image": "luminaria_knight.png"},
    {"name": "Luminária do Super Mário", "description": "Luz ambiente temática para o quarto.",
     "detail": "Decoração geek", "category": "Geek",
     "price": 89.90, "image": "luminaria_super_mario.png"},
    {"name": "Luminária do bloco do Minecraft", "description": "Luz ambiente temática para o quarto.",
     "detail": "Decoração geek", "category": "Geek",
     "price": 89.90, "image": "luminaria_minecraft.png"},
    {"name": "Luminária do Cogumelo do Super Mário", "description": "Luz ambiente temática para o quarto.",
     "detail": "Decoração geek", "category": "Geek",
     "price": 89.90, "image": "luminaria_super_mario_2.png"},
    {"name": "Luminária do Pac Man", "description": "Luz ambiente temática para o quarto.",
     "detail": "Decoração geek", "category": "Geek",
     "price": 89.90, "image": "luminaria_pac_man.png"},
    

    {"name": "Pelúcia do Shadow", "description": "Pelúcia fofa do Shadow.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 74.90, "image": "pelucia_shadow.png"},
    {"name": "Pelúcia do Pou Palhaço", "description": "Pelúcia do Pou Palhaço.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 34.90, "image": "pelucia_pou_palhaco.png"},
    {"name": "Kit Pelúcia do South Park", "description": "Pelúcia do protagonistas de South Park.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 135.90, "image": "pelucia_south_park.png"},
    {"name": "Pelúcia do Charmander", "description": "Pelúcia do Charmander em Homenagem ao Passarangelo.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 55.90, "image": "pelucia_charmander.png"},
    {"name": "Pelúcia do Kenny", "description": "Pelúcia do personagem Kenny de South Park.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 33.95, "image": "pelucia_kenny.png"},
    {"name": "Pelúcia do Cartman", "description": "Pelúcia do personagem Cartman de South Park.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 33.95, "image": "pelucia_cartman.png"},
    {"name": "Pelúcia do Stan", "description": "Pelúcia do personagem Stan de South Park.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 33.95, "image": "pelucia_stan.png"},
    {"name": "Pelúcia do Kyle", "description": "Pelúcia do personagem Kyle de South Park.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 33.95, "image": "pelucia_kyle.png"},
    {"name": "Pelúcia do Foxy", "description": "Pelúcia do personagem Kyle de FNAF.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 35.95, "image": "pelucia_foxy.png"},
    {"name": "Pelúcia da Chica", "description": "Pelúcia da personagem Chica de FNAF.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 35.95, "image": "pelucia_chica.png"},
    {"name": "Pelúcia do Bonnie", "description": "Pelúcia do personagem Bonnie de FNAF.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 35.95, "image": "pelucia_bonnie.png"},
    {"name": "Pelúcia do Lolbit", "description": "Pelúcia do personagem Lolbit de FNAF.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 35.95, "image": "pelucia_Lolbit.png"},

    {"name": "Chaveiro do Batman", "description": "Chaveiro de lego do Batman.",
     "detail": "Chaveiro • Para fãs da DC", "category": "Acessórios",
     "price": 21.90, "image": "chaveiro_lego_batman.png"},
    {"name": "Chaveiro do Robin", "description": "Chaveiro de lego do Robin.",
     "detail": "Chaveiro • Para fãs da DC", "category": "Acessórios",
     "price": 21.90, "image": "chaveiro_lego_robin.png"},  
    {"name": "Chaveiro do Coringa", "description": "Chaveiro de lego do Coringa.",
     "detail": "Chaveiro • Para fãs da DC", "category": "Acessórios",
     "price": 21.90, "image": "chaveiro_lego_coringa.png"},
    {"name": "Chaveiro da Pucca", "description": "Chaveiro da garotinha apaixonada Pucca.",
     "detail": "Chaveiro • Desenho", "category": "Acessórios",
     "price": 10.00, "image": "chaveiro_pucca.png"},
    {"name": "Chaveiro do Garu", "description": "Chaveiro do Garotinho Reservado Garu.",
     "detail": "Chaveiro • Para fãs da DC", "category": "Acessórios",
     "price": 10.00, "image": "chaveiro_garu.png"},  
      

    {"name": "Broche de Coelinho", "description": "Broche de Coelhinho.",
     "detail": "Broche • Coelho Fofo", "category": "Acessórios",
     "price": 6.50, "image": "broche_coelhinho.png"},
    {"name": "Broche da Lua", "description": "Broche para os amantes da Lua.",
     "detail": "Broche • Lua", "category": "Acessórios",
     "price": 6.50, "image": "broche_lua.png"},
    {"name": "Broche de Morango", "description": "Broche de um Moranguinho.",
     "detail": "Broche • Morango", "category": "Acessórios",
     "price": 6.50, "image": "broche_moranguinho.png"},
    {"name": "Kit 6 Broches do Angry Birds", "description": "Broche dos personagens do Angry Birds.",
     "detail": "Broche • Jogo", "category": "Acessórios",
     "price": 25.00, "image": "broche_angry_birds.png"},
    {"name": "Kit 9 Broches dos Super Herois", "description": "Broche dos Herois.",
     "detail": "Broche • Super Herois", "category": "Acessórios",
     "price": 30.00, "image": "broches_super_herois.png"},
    {"name": "2 Broches Snoopy & Woodstock", "description": "Broche de Snoopy e Woodstock.",
     "detail": "Broche • Pin Metal", "category": "Acessórios",
     "price": 15.00, "image": "broche_snoopy_woodstock.png"},
    {"name": "Kit 5 broches da SailorMoon", "description": "Broche das personagens de SailorMoon.",
     "detail": "Broche • Pin Metal", "category": "Acessórios",
     "price": 15.00, "image": "broche_sailor.png"},
 

    {"name": "Pulseira de Casal Creeper", "description": "Pulseira com pingentes dos mobs de Minecraft.",
     "detail": "Pulseira • Miçanga", "category": "Acessórios",
     "price": 29.90, "image": "pulseira__creeper.png"},
    {"name": "Pulseira de Amigos/Casal Roblox", "description": "Pulseira com pingentes dos personagens de Roblox.",
     "detail": "Pulseira • Miçanga", "category": "Acessórios",
     "price": 29.90, "image": "pulseira_roblox.png"},
    {"name": "Pulseira de Amigos/Casal Demon Slayer", "description": "Pulseira da Mitsuri com o Obanai.",
     "detail": "Pulseira • Miçanga", "category": "Acessórios",
     "price": 10.90, "image": "pulseira_slayer.png"},
    {"name": "Pulseira do Batman", "description": "Pulseira para os apaixonados pelo morçego.",
     "detail": "Pulseira • Miçanga", "category": "Acessórios",
     "price": 10.90, "image": "pulseira_batman.png"},
    {"name": "Pulseira de Amigos/Casal Coraline" , "description": "Pulseira de Coraline and Wybie.",
     "detail": "Pulseira • Miçanga", "category": "Acessórios",
     "price": 29.90, "image": "pulseira_coraline.png"},
    {"name": "Pelúcia do Ranpo", "description": "Pelúcia do personagem Ranpo de Bungou Stray Dogs.",
     "detail": "Pelúcia • Companhia macia", "category": "Pelúcias",
     "price": 45.95, "image": "pelucia_ranpo.png"},


]

INITIAL_REVIEWS: dict[str, list[dict]] = {
    "Caneca Astronomia": [
        {"author": "Lucas", "rating": 5, "comment": "Tamanho ideal para café e estampa bem nítida."},
    ],
}


def money(value: float) -> str:
    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def build_product_specs(product: dict) -> tuple[str, list[tuple[str, str]]]:
    cat = str(product.get("category", "Geral"))
    detail = str(product.get("detail", ""))
    name = str(product.get("name", ""))
    idx = next((i + 1 for i, p in enumerate(PRODUCTS) if p.get("name") == name), 1)
    sku = f"MN-{cat[:3].upper()}-{idx:03d}"

    if cat == "Livros":
        extended = (
            f"{product.get('description', '')} Edição selecionada para leitura envolvente, "
            f"com diagramação confortável e acabamento ideal para estante ou leitura diária."
        )
        specs = [
            ("Autor", detail),
            ("Idioma", "Português (BR)"),
            ("Acabamento", "Brochura com orelhas"),
            ("Código SKU", sku),
            ("Disponibilidade", "Pronta entrega • Envio em 24h"),
            ("Garantia", "7 dias para troca"),
        ]
    elif cat in ("Ciência", "Física"):
        extended = (
            f"{product.get('description', '')} Desenvolvido para observação, demonstrações práticas "
            f"e aprendizado visual em casa, na escola ou na mesa de estudos."
        )
        specs = [
            ("Linha / Área", detail),
            ("Indicação", "Estudos, experimentos e bancada"),
            ("Material", "Componentes ópticos e polímero resistente"),
            ("Código SKU", sku),
            ("Disponibilidade", "Em estoque • Envio protegido"),
            ("Garantia", "90 dias contra defeitos"),
        ]
    elif cat == "Pelúcias":
        extended = (
            f"{product.get('description', '')} Toque aveludado e enchimento macio, "
            f"perfeita para decorar o quarto, o setup ou presentear fãs do mundinho nerd."
        )
        specs = [
            ("Tema", detail),
            ("Material", "Pelúcia antialérgica ultra macia"),
            ("Altura média", "22 cm a 28 cm"),
            ("Código SKU", sku),
            ("Disponibilidade", "Pronta entrega"),
            ("Cuidados", "Limpeza superficial com pano úmido"),
        ]
    elif cat == "Acessórios":
        extended = (
            f"{product.get('description', '')} Peça leve e versátil com acabamento detalhado "
            f"para complementar mochilas, chaves, roupas ou penteados no dia a dia."
        )
        specs = [
            ("Tipo / Estilo", detail),
            ("Acabamento", "Liga metálica esmaltada / detalhes finos"),
            ("Uso", "Leve e confortável para uso diário"),
            ("Código SKU", sku),
            ("Disponibilidade", "Pronta entrega"),
            ("Embalagem", "Acompanha saquinho protetor"),
        ]
    else:
        extended = (
            f"{product.get('description', '')} Item pensado para personalizar seu espaço "
            f"com identidade geek, estética nerd e ótima durabilidade."
        )
        specs = [
            ("Coleção", detail),
            ("Indicação", "Setup, decoração e uso diário"),
            ("Acabamento", "Alta definição e resistência"),
            ("Código SKU", sku),
            ("Disponibilidade", "Pronta entrega"),
            ("Garantia", "30 dias contra defeitos"),
        ]

    return extended, specs


def main(page: ft.Page):
    is_dark = True
    c = DARK_THEME

    page.title = "MindNexus | Explore. Aprenda. Descubra."
    page.bgcolor = c["bg"]
    page.padding = 0
    page.theme_mode = ft.ThemeMode.DARK
    page.window.width = 1320
    page.window.height = 800
    page.window.min_width = 900
    page.window.min_height = 640

    cart: list[dict] = []
    orders: list[dict] = []
    last_completed_order: dict | None = None
    reviews_by_product: dict[str, list[dict]] = {
        k: list(v) for k, v in INITIAL_REVIEWS.items()
    }
    selected_category = "Todos"
    selected_nav = "Início"
    revealed_prices: set[str] = set()
    active_review_product: str | None = None
    active_detail_product: dict | None = None
    detail_qty = 1
    draft_rating = 5
    selected_payment = "Pix"
    installments = 1

    user_name = "Visitante"
    user_avatar = "night"
    user_bio = "Explorando livros, ciência, física, cultura geek e acessórios."

    root_row_ref = ft.Ref[ft.Row]()
    sidebar_ref = ft.Ref[ft.Container]()
    main_container_ref = ft.Ref[ft.Container]()
    nav_container_ref = ft.Ref[ft.Column]()
    category_row_ref = ft.Ref[ft.Row]()
    store_sections_ref = ft.Ref[ft.Column]()
    cart_items_column_ref = ft.Ref[ft.Column]()
    completed_banner_ref = ft.Ref[ft.Container]()
    completed_banner_content_ref = ft.Ref[ft.Column]()
    orders_list_ref = ft.Ref[ft.Column]()
    orders_title_ref = ft.Ref[ft.Text]()
    orders_icon_ref = ft.Ref[ft.Icon]()
    cart_title_ref = ft.Ref[ft.Text]()
    cart_icon_ref = ft.Ref[ft.Icon]()
    payment_heading_ref = ft.Ref[ft.Text]()
    total_label_ref = ft.Ref[ft.Text]()
    about_title_ref = ft.Ref[ft.Text]()
    about_subtitle_ref = ft.Ref[ft.Text]()
    about_desc_ref = ft.Ref[ft.Text]()
    about_icon_ref = ft.Ref[ft.Icon]()
    payment_options_row_ref = ft.Ref[ft.Row]()
    reviews_list_ref = ft.Ref[ft.Column]()
    review_form_box_ref = ft.Ref[ft.Container]()
    review_form_heading_ref = ft.Ref[ft.Text]()
    review_comments_heading_ref = ft.Ref[ft.Text]()
    star_buttons_row_ref = ft.Ref[ft.Row]()
    avatar_selector_row_ref = ft.Ref[ft.Row]()
    about_cards_row_ref = ft.Ref[ft.Row]()
    profile_form_box_ref = ft.Ref[ft.Container]()
    profile_form_title_ref = ft.Ref[ft.Text]()
    detail_content_ref = ft.Ref[ft.Column]()
    recommendations_row_ref = ft.Ref[ft.Row]()
    recommendations_title_ref = ft.Ref[ft.Text]()

    def txt_color() -> str:
        return "#FFFFFF" if is_dark else "#000000"

    def logo_color() -> str:
        return c["purple"] if not is_dark else "#FFFFFF"

    def get_avatar_icon(avatar_key: str):
        for key, icon_data, _ in AVATAR_OPTIONS:
            if key == avatar_key:
                return icon_data
        return ft.Icons.NIGHTLIGHT_ROUND

    def render_avatar_icon(avatar_key: str, size: int = 20, color: str | None = None) -> ft.Icon:
        return ft.Icon(get_avatar_icon(avatar_key), size=size, color=color or txt_color())

    def build_brand_logo() -> ft.Control:
        return ft.Image(
            src="logo.png",
            width=205,
            height=160,
            fit=ft.BoxFit.CONTAIN,
            error_content=ft.Text(
                "MindNexus",
                size=28,
                weight=ft.FontWeight.BOLD,
                color=txt_color(),
            ),
        )

    topbar_avatar_icon = render_avatar_icon(user_avatar, size=18, color="#FFFFFF")
    topbar_name_text = ft.Text(user_name, color="#FFFFFF", size=14, weight=ft.FontWeight.W_500)

    profile_preview_avatar = ft.Container(
        width=56,
        height=56,
        bgcolor=c["panel_2"],
        border=ft.Border.all(1, c["purple"]),
        border_radius=16,
        alignment=ft.Alignment.CENTER,
        content=render_avatar_icon(user_avatar, size=30, color="#FFFFFF"),
    )
    profile_preview_name = ft.Text(user_name, size=18, weight=ft.FontWeight.BOLD, color="#FFFFFF")
    profile_stats_text = ft.Text("", size=12, color="#FFFFFF")

    profile_name_field = ft.TextField(
        label="Nome do perfil",
        value=user_name,
        bgcolor=c["panel"],
        border_color=c["border"],
        focused_border_color=c["purple"],
        color="#FFFFFF",
        label_style=ft.TextStyle(color="#FFFFFF"),
        height=46,
        text_size=13,
    )
    profile_bio_field = ft.TextField(
        label="Interesses / Bio curta",
        value=user_bio,
        bgcolor=c["panel"],
        border_color=c["border"],
        focused_border_color=c["purple"],
        color="#FFFFFF",
        label_style=ft.TextStyle(color="#FFFFFF"),
        height=46,
        text_size=13,
    )

    review_title_text = ft.Text(
        "Avaliações e comentários",
        size=20,
        weight=ft.FontWeight.BOLD,
        color="#FFFFFF",
    )
    review_summary_text = ft.Text("", size=13, color="#FFFFFF")
    review_author_field = ft.TextField(
        label="Seu nome (opcional)",
        hint_text="Ex.: Maria",
        bgcolor=c["panel"],
        border_color=c["border"],
        focused_border_color=c["purple"],
        color="#FFFFFF",
        label_style=ft.TextStyle(color="#FFFFFF"),
        hint_style=ft.TextStyle(color="#FFFFFF"),
        height=46,
        text_size=13,
    )
    review_comment_field = ft.TextField(
        label="Seu comentário",
        hint_text="O que você achou do produto?",
        bgcolor=c["panel"],
        border_color=c["border"],
        focused_border_color=c["purple"],
        color="#FFFFFF",
        label_style=ft.TextStyle(color="#FFFFFF"),
        hint_style=ft.TextStyle(color="#FFFFFF"),
        multiline=True,
        min_lines=2,
        max_lines=4,
        text_size=13,
    )

    cart_total_text = ft.Text(money(0), size=20, weight=ft.FontWeight.BOLD, color="#FFFFFF")
    payment_summary_text = ft.Text("", size=12, color="#FFFFFF")
    installments_dropdown = ft.Dropdown(
        label="Parcelas (Cartão de Crédito)",
        value="1",
        visible=False,
        width=240,
        bgcolor=c["panel_2"],
        border_color=c["border"],
        focused_border_color=c["purple"],
        color="#FFFFFF",
        label_style=ft.TextStyle(color="#FFFFFF"),
        options=[
            ft.dropdown.Option("1", "1x sem juros"),
            ft.dropdown.Option("2", "2x sem juros"),
            ft.dropdown.Option("3", "3x sem juros"),
            ft.dropdown.Option("6", "6x sem juros"),
        ],
    )

    product_area = ft.Row(wrap=True, spacing=12, run_spacing=12)
    cart_count = ft.Text("0", color="#FFFFFF", weight=ft.FontWeight.BOLD, size=13)
    orders_count = ft.Text("0", color="#FFFFFF", weight=ft.FontWeight.BOLD, size=13)
    status_text = ft.Text("", color="#FFFFFF", size=12)

    search_field = ft.TextField(
        hint_text="Buscar por nome, pelúcia, ciência, física, geek, acessórios...",
        prefix_icon=ft.Icons.SEARCH,
        border_radius=24,
        bgcolor=c["panel"],
        border_color=c["border"],
        focused_border_color=c["purple"],
        color="#FFFFFF",
        hint_style=ft.TextStyle(color="#FFFFFF"),
        height=42,
        text_size=14,
        expand=True,
    )

    def show_message(message: str):
        status_text.value = message
        status_text.color = txt_color()
        page.update()

    def count_user_reviews() -> int:
        return sum(
            1
            for items in reviews_by_product.values()
            for r in items
            if r["author"] == user_name
        )

    def build_avatar_selector_controls():
        tc = txt_color()
        controls: list[ft.Control] = []
        for key, icon_data, label in AVATAR_OPTIONS:
            is_chosen = key == user_avatar
            controls.append(
                ft.Container(
                    width=44,
                    height=44,
                    bgcolor=c["purple"] if is_chosen else c["panel"],
                    border=ft.Border.all(
                        1.5 if is_chosen else 1,
                        c["lilac"] if is_chosen else c["border"],
                    ),
                    border_radius=12,
                    alignment=ft.Alignment.CENTER,
                    tooltip=label,
                    on_click=lambda e, k=key: select_profile_avatar(k),
                    content=ft.Icon(
                        icon_data,
                        size=21,
                        color="#FFFFFF" if is_chosen else tc,
                    ),
                )
            )
        return controls

    def select_profile_avatar(avatar_key: str):
        nonlocal user_avatar
        user_avatar = avatar_key
        topbar_avatar_icon.name = get_avatar_icon(user_avatar)
        profile_preview_avatar.content = render_avatar_icon(user_avatar, size=30, color=txt_color())
        if avatar_selector_row_ref.current:
            avatar_selector_row_ref.current.controls = build_avatar_selector_controls()
        page.update()

    def rebuild_profile_panel():
        tc = txt_color()
        profile_panel.bgcolor = c["panel"]
        profile_panel.border = ft.Border.all(1, c["purple"])
        if profile_form_box_ref.current:
            profile_form_box_ref.current.bgcolor = c["panel_2"]
            profile_form_box_ref.current.border = ft.Border.all(1, c["border"])
        if profile_form_title_ref.current:
            profile_form_title_ref.current.color = tc
        profile_preview_avatar.bgcolor = c["panel_2"]
        profile_preview_avatar.border = ft.Border.all(1, c["purple"])
        profile_preview_avatar.content = render_avatar_icon(user_avatar, size=30, color=tc)
        profile_preview_name.value = user_name
        profile_preview_name.color = tc
        profile_name_field.value = user_name
        profile_name_field.bgcolor = c["panel"]
        profile_name_field.border_color = c["border"]
        profile_name_field.focused_border_color = c["purple"]
        profile_name_field.color = tc
        profile_name_field.label_style = ft.TextStyle(color=tc)
        profile_bio_field.value = user_bio
        profile_bio_field.bgcolor = c["panel"]
        profile_bio_field.border_color = c["border"]
        profile_bio_field.focused_border_color = c["purple"]
        profile_bio_field.color = tc
        profile_bio_field.label_style = ft.TextStyle(color=tc)
        total_cart = sum(item["price"] for item in cart)
        profile_stats_text.value = (
            f"Itens no carrinho: {len(cart)} ({money(total_cart)}) • "
            f"Pedidos: {len(orders)} • Avaliações como {user_name}: {count_user_reviews()}"
        )
        profile_stats_text.color = tc
        if avatar_selector_row_ref.current:
            avatar_selector_row_ref.current.controls = build_avatar_selector_controls()

    def save_profile(e=None):
        nonlocal user_name, user_bio
        cleaned_name = (profile_name_field.value or "").strip() or "Visitante"
        cleaned_bio = (profile_bio_field.value or "").strip()
        user_name = cleaned_name
        user_bio = cleaned_bio
        topbar_name_text.value = user_name
        review_author_field.hint_text = f"Ex.: {user_name}"
        rebuild_profile_panel()
        show_message(f"Perfil atualizado para {user_name}!")

    def open_profile_panel(e=None):
        nonlocal selected_nav
        selected_nav = "Perfil"
        sync_section_visibility()
        rebuild_nav()
        rebuild_profile_panel()
        page.update()

    profile_panel = ft.Container(
        visible=False,
        bgcolor=c["panel"],
        border=ft.Border.all(1, c["purple"]),
        border_radius=18,
        padding=20,
        content=ft.Column(
            spacing=14,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    wrap=True,
                    spacing=10,
                    controls=[
                        ft.Row(
                            spacing=12,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                profile_preview_avatar,
                                ft.Column(
                                    spacing=2,
                                    controls=[
                                        profile_preview_name,
                                        profile_stats_text,
                                    ],
                                ),
                            ],
                        ),
                        ft.Button(
                            content="Voltar aos produtos",
                            icon=ft.Icons.ARROW_BACK,
                            style=ft.ButtonStyle(
                                bgcolor=c["purple"],
                                color="#FFFFFF",
                                shape=ft.RoundedRectangleBorder(radius=14),
                                padding=ft.Padding.symmetric(horizontal=14, vertical=8),
                            ),
                            on_click=lambda e: select_nav_section("Produtos"),
                        ),
                    ],
                ),
                ft.Container(
                    ref=profile_form_box_ref,
                    bgcolor=c["panel_2"],
                    border=ft.Border.all(1, c["border"]),
                    border_radius=14,
                    padding=14,
                    content=ft.Column(
                        spacing=10,
                        controls=[
                            ft.Text(
                                ref=profile_form_title_ref,
                                value="Escolha seu ícone de perfil",
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color="#FFFFFF",
                            ),
                            ft.Row(
                                ref=avatar_selector_row_ref,
                                wrap=True,
                                spacing=8,
                                controls=build_avatar_selector_controls(),
                            ),
                            profile_name_field,
                            profile_bio_field,
                            ft.Button(
                                content="Salvar perfil",
                                icon=ft.Icons.CHECK,
                                style=ft.ButtonStyle(
                                    bgcolor=c["purple"],
                                    color="#FFFFFF",
                                    shape=ft.RoundedRectangleBorder(radius=12),
                                    padding=ft.Padding.symmetric(horizontal=16, vertical=10),
                                ),
                                on_click=save_profile,
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )

    def get_rating_summary(product_name: str) -> str:
        items = reviews_by_product.get(product_name, [])
        if not items:
            return "★ Sem avaliações"
        avg = sum(r["rating"] for r in items) / len(items)
        return f"★ {avg:.1f} ({len(items)})"

    def set_draft_rating(stars: int):
        nonlocal draft_rating
        draft_rating = stars
        rebuild_star_selector()
        page.update()

    def build_star_selector_controls():
        tc = txt_color()
        controls: list[ft.Control] = []
        for s in range(1, 6):
            active = s <= draft_rating
            controls.append(
                ft.IconButton(
                    icon=ft.Icons.STAR if active else ft.Icons.STAR_BORDER,
                    icon_color=tc if active else c["muted"],
                    icon_size=26,
                    tooltip=f"{s} estrela(s)",
                    on_click=lambda e, val=s: set_draft_rating(val),
                )
            )
        controls.append(
            ft.Text(f"{draft_rating}/5", size=13, weight=ft.FontWeight.BOLD, color=tc)
        )
        return controls

    def rebuild_star_selector():
        if star_buttons_row_ref.current:
            star_buttons_row_ref.current.controls = build_star_selector_controls()

    def rebuild_reviews_panel():
        tc = txt_color()
        reviews_panel.bgcolor = c["panel"]
        reviews_panel.border = ft.Border.all(1, c["purple"])

        if review_form_box_ref.current:
            review_form_box_ref.current.bgcolor = c["panel_2"]
            review_form_box_ref.current.border = ft.Border.all(1, c["border"])
        if review_form_heading_ref.current:
            review_form_heading_ref.current.color = tc
        if review_comments_heading_ref.current:
            review_comments_heading_ref.current.color = tc

        for field in (review_author_field, review_comment_field):
            field.bgcolor = c["panel"]
            field.border_color = c["border"]
            field.focused_border_color = c["purple"]
            field.color = tc
            field.label_style = ft.TextStyle(color=tc)
            field.hint_style = ft.TextStyle(color=tc)

        if not active_review_product:
            return
        review_title_text.value = f"Avaliações • {active_review_product}"
        review_title_text.color = tc
        items = reviews_by_product.get(active_review_product, [])
        if items:
            avg = sum(r["rating"] for r in items) / len(items)
            review_summary_text.value = (
                f"Média: ★ {avg:.1f} de 5 • {len(items)} avaliação(ões)"
            )
        else:
            review_summary_text.value = "Ainda não há avaliações para este produto. Seja o primeiro!"
        review_summary_text.color = tc

        rebuild_star_selector()

        if not reviews_list_ref.current:
            return

        if not items:
            reviews_list_ref.current.controls = [
                ft.Container(
                    bgcolor=c["panel_2"],
                    border=ft.Border.all(1, c["border"]),
                    border_radius=12,
                    padding=14,
                    content=ft.Text("Nenhum comentário ainda.", color=tc, size=13),
                )
            ]
            return

        cards: list[ft.Control] = []
        for rev in reversed(items):
            stars_str = "★" * rev["rating"] + "☆" * (5 - rev["rating"])
            cards.append(
                ft.Container(
                    bgcolor=c["panel_2"],
                    border=ft.Border.all(1, c["border"]),
                    border_radius=12,
                    padding=12,
                    content=ft.Column(
                        spacing=4,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        rev["author"],
                                        size=13,
                                        weight=ft.FontWeight.BOLD,
                                        color=tc,
                                    ),
                                    ft.Text(
                                        f"{stars_str} ({rev['rating']}/5)",
                                        size=12,
                                        weight=ft.FontWeight.BOLD,
                                        color=tc,
                                    ),
                                ],
                            ),
                            ft.Text(rev["comment"], size=13, color=tc),
                        ],
                    ),
                )
            )
        reviews_list_ref.current.controls = cards

    def submit_review(e=None):
        nonlocal draft_rating
        if not active_review_product:
            return
        comment = (review_comment_field.value or "").strip()
        if not comment:
            show_message("Escreva um comentário antes de publicar sua avaliação.")
            return

        author = (review_author_field.value or "").strip() or user_name
        reviews_by_product.setdefault(active_review_product, []).append(
            {
                "author": author,
                "rating": draft_rating,
                "comment": comment,
            }
        )
        review_comment_field.value = ""
        draft_rating = 5
        rebuild_reviews_panel()
        refresh_products()
        show_message(f"Avaliação publicada em {active_review_product}!")

    def open_product_reviews(product_name: str):
        nonlocal active_review_product, selected_nav, draft_rating
        active_review_product = product_name
        draft_rating = 5
        selected_nav = "Avaliações"
        sync_section_visibility()
        rebuild_nav()
        rebuild_reviews_panel()
        page.update()

    reviews_panel = ft.Container(
        visible=False,
        bgcolor=c["panel"],
        border=ft.Border.all(1, c["purple"]),
        border_radius=18,
        padding=20,
        content=ft.Column(
            spacing=14,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    wrap=True,
                    spacing=10,
                    controls=[
                        ft.Column(
                            spacing=2,
                            controls=[
                                review_title_text,
                                review_summary_text,
                            ],
                        ),
                        ft.Button(
                            content="Voltar aos produtos",
                            icon=ft.Icons.ARROW_BACK,
                            style=ft.ButtonStyle(
                                bgcolor=c["purple"],
                                color="#FFFFFF",
                                shape=ft.RoundedRectangleBorder(radius=14),
                                padding=ft.Padding.symmetric(horizontal=14, vertical=8),
                            ),
                            on_click=lambda e: select_nav_section("Produtos"),
                        ),
                    ],
                ),
                ft.Container(
                    ref=review_form_box_ref,
                    bgcolor=c["panel_2"],
                    border=ft.Border.all(1, c["border"]),
                    border_radius=14,
                    padding=14,
                    content=ft.Column(
                        spacing=10,
                        controls=[
                            ft.Text(
                                ref=review_form_heading_ref,
                                value="Deixe sua nota e comentário",
                                size=14,
                                weight=ft.FontWeight.BOLD,
                                color="#FFFFFF",
                            ),
                            ft.Row(
                                ref=star_buttons_row_ref,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=2,
                                controls=build_star_selector_controls(),
                            ),
                            review_author_field,
                            review_comment_field,
                            ft.Button(
                                content="Publicar avaliação",
                                icon=ft.Icons.SEND,
                                style=ft.ButtonStyle(
                                    bgcolor=c["purple"],
                                    color="#FFFFFF",
                                    shape=ft.RoundedRectangleBorder(radius=12),
                                    padding=ft.Padding.symmetric(horizontal=16, vertical=10),
                                ),
                                on_click=submit_review,
                            ),
                        ],
                    ),
                ),
                ft.Text(
                    ref=review_comments_heading_ref,
                    value="Comentários dos compradores",
                    size=15,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
                ft.Column(
                    ref=reviews_list_ref,
                    spacing=10,
                    controls=[],
                ),
            ],
        ),
    )

    def get_recommendations_for(product: dict) -> list[dict]:
        p_cat = product.get("category")
        p_name = product.get("name")
        same_cat = [
            p for p in PRODUCTS
            if p.get("category") == p_cat and p.get("name") != p_name
        ]
        other_cats = [
            p for p in PRODUCTS
            if p.get("category") != p_cat and p.get("name") != p_name
        ]
        mixed: list[dict] = []
        if same_cat:
            mixed.append(same_cat[0])
        seen_cats = {p_cat}
        for item in other_cats:
            item_cat = item.get("category")
            if item_cat not in seen_cats:
                mixed.append(item)
                seen_cats.add(item_cat)
            if len(mixed) >= 4:
                break
        if len(mixed) < 4:
            for item in same_cat[1:] + other_cats:
                if item not in mixed:
                    mixed.append(item)
                if len(mixed) >= 4:
                    break
        return mixed[:4]

    def build_recommendation_card(rec: dict) -> ft.Control:
        tc = txt_color()
        return ft.Container(
            width=215,
            height=212,
            bgcolor=c["panel_2"],
            border=ft.Border.all(1, c["border"]),
            border_radius=14,
            padding=10,
            on_click=lambda e, p=rec: open_product_detail(p),
            content=ft.Column(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                spacing=4,
                controls=[
                    ft.Container(
                        height=76,
                        bgcolor=c["card_img_bg"],
                        border_radius=10,
                        alignment=ft.Alignment.CENTER,
                        content=product_visual(rec),
                    ),
                    ft.Text(
                        str(rec.get("category", "")),
                        size=10,
                        weight=ft.FontWeight.BOLD,
                        color=c["purple"] if not is_dark else c["lilac"],
                    ),
                    ft.Text(
                        str(rec.get("name", "")),
                        size=13,
                        weight=ft.FontWeight.BOLD,
                        color=tc,
                        max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                    ft.Text(
                        str(rec.get("description", "")),
                        size=11,
                        color=tc,
                        max_lines=2,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Text(
                                money(float(rec.get("price", 0.0))),
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color=tc,
                            ),
                            ft.Text(
                                "Ver detalhes",
                                size=11,
                                weight=ft.FontWeight.BOLD,
                                color=c["purple"] if not is_dark else tc,
                            ),
                        ],
                    ),
                ],
            ),
        )

    def change_detail_qty(delta: int):
        nonlocal detail_qty
        detail_qty = max(1, min(10, detail_qty + delta))
        rebuild_detail_panel()
        page.update()

    def rebuild_detail_panel():
        tc = txt_color()
        lc = logo_color()
        product_detail_panel.bgcolor = c["panel"]
        product_detail_panel.border = ft.Border.all(1, c["purple"])
        if recommendations_title_ref.current:
            recommendations_title_ref.current.color = tc

        if not active_detail_product or not detail_content_ref.current:
            return

        p = active_detail_product
        p_name = str(p.get("name", "Produto"))
        p_cat = str(p.get("category", ""))
        p_detail = str(p.get("detail", ""))
        p_price = float(p.get("price", 0.0))
        pix_price = round(p_price * 0.95, 2)
        parcel_6x = p_price / 6
        rating_badge = get_rating_summary(p_name)
        in_cart_count = sum(1 for item in cart if item.get("name") == p_name)
        extended_desc, specs = build_product_specs(p)

        spec_cards: list[ft.Control] = []
        for label, val in specs:
            spec_cards.append(
                ft.Container(
                    width=245,
                    bgcolor=c["panel"],
                    border=ft.Border.all(1, c["border"]),
                    border_radius=12,
                    padding=ft.Padding.symmetric(horizontal=12, vertical=9),
                    content=ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text(
                                label,
                                size=11,
                                color=c["purple"] if not is_dark else c["lilac"],
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Text(
                                val,
                                size=12,
                                color=tc,
                                max_lines=2,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                        ],
                    ),
                )
            )

        qty_selector = ft.Container(
            bgcolor=c["panel"],
            border=ft.Border.all(1, c["border"]),
            border_radius=12,
            padding=ft.Padding.symmetric(horizontal=8, vertical=2),
            content=ft.Row(
                spacing=6,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text("Qtd:", size=12, weight=ft.FontWeight.BOLD, color=tc),
                    ft.IconButton(
                        icon=ft.Icons.REMOVE,
                        icon_size=16,
                        icon_color=tc,
                        tooltip="Diminuir quantidade",
                        on_click=lambda e: change_detail_qty(-1),
                    ),
                    ft.Text(
                        str(detail_qty),
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        color=tc,
                    ),
                    ft.IconButton(
                        icon=ft.Icons.ADD,
                        icon_size=16,
                        icon_color=tc,
                        tooltip="Aumentar quantidade",
                        on_click=lambda e: change_detail_qty(1),
                    ),
                ],
            ),
        )

        info_column = ft.Column(
            spacing=8,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    wrap=True,
                    spacing=8,
                    controls=[
                        ft.Text(
                            p_name,
                            size=22,
                            weight=ft.FontWeight.BOLD,
                            color=tc,
                        ),
                        ft.Text(
                            rating_badge,
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=tc,
                        ),
                    ],
                ),
                ft.Text(
                    extended_desc,
                    size=13,
                    color=tc,
                ),
                ft.Text(
                    f"Categoria: {p_cat} • Autor / Linha: {p_detail}",
                    size=12,
                    color=tc,
                ),
                ft.Row(
                    wrap=True,
                    spacing=14,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            money(p_price),
                            size=24,
                            weight=ft.FontWeight.BOLD,
                            color=tc,
                        ),
                        ft.Container(
                            bgcolor=c["panel"],
                            border=ft.Border.all(1, c["purple"]),
                            border_radius=10,
                            padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                            content=ft.Text(
                                f"Pix (5% off): {money(pix_price)} • ou 6x de {money(parcel_6x)}",
                                size=12,
                                weight=ft.FontWeight.W_500,
                                color=tc,
                            ),
                        ),
                    ],
                ),
                ft.Text(
                    f"No carrinho agora: {in_cart_count} unidade(s) • Subtotal selecionado ({detail_qty}x): {money(p_price * detail_qty)}",
                    size=12,
                    color=tc,
                ),
                ft.Row(
                    wrap=True,
                    spacing=10,
                    run_spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        qty_selector,
                        ft.Button(
                            content="Comprar agora",
                            icon=ft.Icons.SHOPPING_CART,
                            style=ft.ButtonStyle(
                                bgcolor=c["purple"],
                                color="#FFFFFF",
                                shape=ft.RoundedRectangleBorder(radius=12),
                                padding=ft.Padding.symmetric(horizontal=16, vertical=10),
                            ),
                            on_click=lambda e, prod=p: buy_now_product(prod, detail_qty),
                        ),
                        ft.Button(
                            content="Adicionar ao carrinho",
                            icon=ft.Icons.ADD,
                            style=ft.ButtonStyle(
                                bgcolor=c["panel"],
                                color=tc,
                                side=ft.BorderSide(1, c["border"]),
                                shape=ft.RoundedRectangleBorder(radius=12),
                                padding=ft.Padding.symmetric(horizontal=16, vertical=10),
                            ),
                            on_click=lambda e, prod=p: keep_in_cart_product(prod, detail_qty),
                        ),
                        ft.Button(
                            content="Avaliar produto",
                            icon=ft.Icons.STAR_BORDER,
                            style=ft.ButtonStyle(
                                bgcolor=c["panel"],
                                color=tc,
                                side=ft.BorderSide(1, c["border"]),
                                shape=ft.RoundedRectangleBorder(radius=12),
                                padding=ft.Padding.symmetric(horizontal=14, vertical=10),
                            ),
                            on_click=lambda e, name=p_name: open_product_reviews(name),
                        ),
                    ],
                ),
            ],
        )

        detail_content_ref.current.controls = [
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                wrap=True,
                spacing=10,
                controls=[
                    ft.Row(
                        spacing=8,
                        controls=[
                            ft.Icon(ft.Icons.STAR, color=lc, size=20),
                            ft.Text(
                                f"{p_cat} • {p_detail}",
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color=tc,
                            ),
                        ],
                    ),
                    ft.Button(
                        content="Voltar aos produtos",
                        icon=ft.Icons.ARROW_BACK,
                        style=ft.ButtonStyle(
                            bgcolor=c["purple"],
                            color="#FFFFFF",
                            shape=ft.RoundedRectangleBorder(radius=14),
                            padding=ft.Padding.symmetric(horizontal=14, vertical=8),
                        ),
                        on_click=lambda e: select_nav_section("Produtos"),
                    ),
                ],
            ),
            ft.Container(
                bgcolor=c["panel_2"],
                border=ft.Border.all(1, c["border"]),
                border_radius=16,
                padding=16,
                content=ft.Column(
                    spacing=14,
                    controls=[
                        ft.Row(
                            wrap=True,
                            spacing=18,
                            run_spacing=14,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Container(
                                    width=220,
                                    height=175,
                                    bgcolor=c["card_img_bg"],
                                    border_radius=14,
                                    alignment=ft.Alignment.CENTER,
                                    content=product_visual(p),
                                ),
                                ft.Container(
                                    width=600,
                                    content=info_column,
                                ),
                            ],
                        ),
                        ft.Divider(color=c["border"]),
                        ft.Text(
                            "Ficha técnica e informações adicionais",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color=tc,
                        ),
                        ft.Row(
                            wrap=True,
                            spacing=10,
                            run_spacing=10,
                            controls=spec_cards,
                        ),
                    ],
                ),
            ),
        ]

        if recommendations_row_ref.current:
            recs = get_recommendations_for(p)
            recommendations_row_ref.current.controls = [
                build_recommendation_card(item) for item in recs
            ]

    def open_product_detail(product: dict):
        nonlocal active_detail_product, selected_nav, detail_qty
        try:
            active_detail_product = product
            detail_qty = 1
            selected_nav = "Detalhes"
            sync_section_visibility()
            rebuild_nav()
            rebuild_detail_panel()
            show_message(f'Visualizando detalhes de {product.get("name", "produto")}.')
            page.update()
        except Exception as err:
            show_message(f"Erro ao abrir detalhes: {err}")

    def buy_now_product(product: dict, qty: int = 1):
        nonlocal selected_nav
        for _ in range(max(1, qty)):
            cart.append(product)
        selected_nav = "Carrinho"
        sync_section_visibility()
        rebuild_nav()
        rebuild_cart_view()
        show_message(
            f'{qty}x {product["name"]} adicionado(s)! Revise e confirme o pagamento no carrinho.'
        )
        page.update()

    def keep_in_cart_product(product: dict, qty: int = 1):
        for _ in range(max(1, qty)):
            cart.append(product)
        rebuild_cart_view()
        rebuild_detail_panel()
        show_message(
            f'{qty}x {product["name"]} adicionado(s) ao carrinho ({len(cart)} item(ns) no total).'
        )
        page.update()

    product_detail_panel = ft.Container(
        visible=False,
        bgcolor=c["panel"],
        border=ft.Border.all(1, c["purple"]),
        border_radius=18,
        padding=20,
        content=ft.Column(
            spacing=14,
            controls=[
                ft.Column(ref=detail_content_ref, spacing=12, controls=[]),
                ft.Divider(color=c["border"]),
                ft.Text(
                    ref=recommendations_title_ref,
                    value="Talvez você possa gostar",
                    size=17,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
                ft.Row(
                    ref=recommendations_row_ref,
                    wrap=True,
                    spacing=10,
                    run_spacing=10,
                    controls=[],
                ),
            ],
        ),
    )

    def get_final_total(subtotal: float) -> float:
        if selected_payment == "Pix":
            return round(subtotal * 0.95, 2)
        return subtotal

    def update_payment_summary(subtotal: float):
        tc = txt_color()
        installments_dropdown.visible = selected_payment == "Cartão de Crédito"
        installments_dropdown.bgcolor = c["panel_2"]
        installments_dropdown.color = tc
        installments_dropdown.label_style = ft.TextStyle(color=tc)
        final_val = get_final_total(subtotal)
        cart_total_text.value = money(final_val)
        cart_total_text.color = tc
        payment_summary_text.color = tc

        if subtotal <= 0:
            payment_summary_text.value = f"Forma selecionada: {selected_payment} • Adicione itens ao carrinho"
            return

        if selected_payment == "Pix":
            payment_summary_text.value = (
                f"Pix (5% off): {money(final_val)} • Pagamento instantâneo"
            )
        elif selected_payment == "Cartão de Crédito":
            parcela = final_val / max(1, installments)
            payment_summary_text.value = (
                f"Cartão de Crédito: {installments}x de {money(parcela)} sem juros"
            )
        elif selected_payment == "Cartão de Débito":
            payment_summary_text.value = f"Cartão de Débito: {money(final_val)} à vista"
        else:
            payment_summary_text.value = f"Boleto Bancário: {money(final_val)} (até 3 dias úteis)"

    def build_payment_option_controls():
        tc = txt_color()
        controls: list[ft.Control] = []
        for method_name, method_icon, method_desc in PAYMENT_METHODS:
            is_selected = method_name == selected_payment
            controls.append(
                ft.Container(
                    width=210,
                    height=88,
                    bgcolor=c["panel_2"] if is_selected else c["panel"],
                    border=ft.Border.all(
                        1.5 if is_selected else 1,
                        c["purple"] if is_selected else c["border"],
                    ),
                    border_radius=12,
                    padding=10,
                    on_click=lambda e, m=method_name: choose_payment_method(m),
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=4,
                        controls=[
                            ft.Row(
                                spacing=8,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(
                                        method_icon,
                                        size=18,
                                        color=tc,
                                    ),
                                    ft.Text(
                                        method_name,
                                        size=13,
                                        weight=ft.FontWeight.BOLD,
                                        color=tc,
                                    ),
                                ],
                            ),
                            ft.Text(
                                method_desc,
                                size=11,
                                color=tc,
                                max_lines=2,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                        ],
                    ),
                )
            )
        return controls

    def choose_payment_method(method_name: str):
        nonlocal selected_payment
        selected_payment = method_name
        if payment_options_row_ref.current:
            payment_options_row_ref.current.controls = build_payment_option_controls()
        subtotal = sum(item["price"] for item in cart)
        update_payment_summary(subtotal)
        page.update()

    def on_installments_change(e):
        nonlocal installments
        try:
            installments = int(installments_dropdown.value or "1")
        except ValueError:
            installments = 1
        subtotal = sum(item["price"] for item in cart)
        update_payment_summary(subtotal)
        page.update()

    installments_dropdown.on_change = on_installments_change

    def cancel_order(order_id: int):
        nonlocal last_completed_order
        target = next((o for o in orders if o["id"] == order_id), None)
        if not target:
            return
        if target["status"] == "Cancelado":
            show_message(f"Pedido #{order_id} já está cancelado.")
            return
        target["status"] = "Cancelado"
        if last_completed_order and last_completed_order["id"] == order_id:
            last_completed_order = dict(target)
        rebuild_orders_view()
        rebuild_completed_banner()
        show_message(f"Pedido #{order_id} cancelado.")
        page.update()

    def rebuild_orders_view():
        tc = txt_color()
        lc = logo_color()
        orders_panel.bgcolor = c["panel"]
        orders_panel.border = ft.Border.all(1, c["purple"])
        if orders_title_ref.current:
            orders_title_ref.current.color = tc
        if orders_icon_ref.current:
            orders_icon_ref.current.color = lc

        orders_count.value = str(len(orders))
        orders_count.color = "#FFFFFF" if (selected_nav == "Pedidos" or is_dark) else tc

        if not orders_list_ref.current:
            return

        if not orders:
            orders_list_ref.current.controls = [
                ft.Container(
                    bgcolor=c["panel_2"],
                    border=ft.Border.all(1, c["border"]),
                    border_radius=12,
                    padding=18,
                    content=ft.Text(
                        "Você ainda não finalizou nenhuma compra na MindNexus.",
                        color=tc,
                        size=13,
                    ),
                )
            ]
            return

        order_cards: list[ft.Control] = []
        for order in reversed(orders):
            item_names = ", ".join(item["name"] for item in order["items"])
            parcel_info = (
                f" ({order['installments']}x)"
                if order["payment_method"] == "Cartão de Crédito" and order["installments"] > 1
                else ""
            )
            is_cancelled = order["status"] == "Cancelado"
            order_cards.append(
                ft.Container(
                    bgcolor=c["panel_2"],
                    border=ft.Border.all(1, c["border"]),
                    border_radius=14,
                    padding=14,
                    content=ft.Column(
                        spacing=6,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                wrap=True,
                                spacing=8,
                                controls=[
                                    ft.Text(
                                        f'Pedido #{order["id"]} • {order["status"]}',
                                        size=15,
                                        weight=ft.FontWeight.BOLD,
                                        color=tc,
                                    ),
                                    ft.Row(
                                        spacing=8,
                                        wrap=True,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Text(
                                                money(order["total"]),
                                                size=15,
                                                weight=ft.FontWeight.BOLD,
                                                color=tc,
                                            ),
                                            ft.Button(
                                                content="Cancelar pedido",
                                                icon=ft.Icons.CANCEL_OUTLINED,
                                                disabled=is_cancelled,
                                                style=ft.ButtonStyle(
                                                    bgcolor=c["panel"],
                                                    color=tc,
                                                    side=ft.BorderSide(1, c["border"]),
                                                    shape=ft.RoundedRectangleBorder(radius=10),
                                                    padding=ft.Padding.symmetric(horizontal=10, vertical=6),
                                                ),
                                                on_click=lambda e, oid=order["id"]: cancel_order(oid),
                                            ),
                                        ],
                                    ),
                                ],
                            ),
                            ft.Text(
                                f'Data: {order["created_at"]} • Pagamento: {order["payment_method"]}{parcel_info}',
                                size=12,
                                color=tc,
                            ),
                            ft.Text(
                                f'Itens ({len(order["items"])}): {item_names}',
                                size=13,
                                color=tc,
                            ),
                        ],
                    ),
                )
            )
        orders_list_ref.current.controls = order_cards

    orders_panel = ft.Container(
        visible=False,
        bgcolor=c["panel"],
        border=ft.Border.all(1, c["purple"]),
        border_radius=18,
        padding=20,
        content=ft.Column(
            spacing=14,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    wrap=True,
                    spacing=10,
                    controls=[
                        ft.Row(
                            spacing=10,
                            controls=[
                                ft.Icon(
                                    ft.Icons.RECEIPT_LONG,
                                    ref=orders_icon_ref,
                                    color="#FFFFFF",
                                    size=24,
                                ),
                                ft.Text(
                                    ref=orders_title_ref,
                                    value="Meus Pedidos",
                                    size=20,
                                    weight=ft.FontWeight.BOLD,
                                    color="#FFFFFF",
                                ),
                            ],
                        ),
                        ft.Button(
                            content="Continuar comprando",
                            icon=ft.Icons.ARROW_BACK,
                            style=ft.ButtonStyle(
                                bgcolor=c["purple"],
                                color="#FFFFFF",
                                shape=ft.RoundedRectangleBorder(radius=14),
                                padding=ft.Padding.symmetric(horizontal=14, vertical=8),
                            ),
                            on_click=lambda e: select_nav_section("Produtos"),
                        ),
                    ],
                ),
                ft.Column(
                    ref=orders_list_ref,
                    spacing=10,
                    controls=[],
                ),
            ],
        ),
    )

    def dismiss_completed_banner(e=None):
        nonlocal last_completed_order
        last_completed_order = None
        rebuild_completed_banner()
        page.update()

    def rebuild_completed_banner():
        tc = txt_color()
        if not completed_banner_ref.current or not completed_banner_content_ref.current:
            return

        if not last_completed_order:
            completed_banner_ref.current.visible = False
            completed_banner_content_ref.current.controls = []
            return

        completed_banner_ref.current.visible = True
        completed_banner_ref.current.bgcolor = c["panel_2"]
        completed_banner_ref.current.border = ft.Border.all(1.5, c["purple"])

        order = last_completed_order
        resumo_itens = ", ".join(item["name"] for item in order["items"])
        is_cancelled = order["status"] == "Cancelado"
        banner_heading = (
            f'Pedido #{order["id"]} cancelado'
            if is_cancelled
            else f'Compra finalizada! Pedido #{order["id"]}'
        )
        banner_subtext = (
            f'Status: Cancelado • Valor: {money(order["total"])} • Itens: {resumo_itens}'
            if is_cancelled
            else f'Total pago: {money(order["total"])} • Forma: {order["payment_method"]} • Itens: {resumo_itens}'
        )
        action_buttons: list[ft.Control] = [
            ft.Button(
                content="Ver pedidos",
                icon=ft.Icons.RECEIPT_LONG,
                style=ft.ButtonStyle(
                    bgcolor=c["purple"],
                    color="#FFFFFF",
                    shape=ft.RoundedRectangleBorder(radius=12),
                    padding=ft.Padding.symmetric(horizontal=12, vertical=7),
                ),
                on_click=lambda e: select_nav_section("Pedidos"),
            ),
        ]
        if not is_cancelled:
            action_buttons.append(
                ft.Button(
                    content="Cancelar pedido",
                    icon=ft.Icons.CANCEL_OUTLINED,
                    style=ft.ButtonStyle(
                        bgcolor=c["panel"],
                        color=tc,
                        side=ft.BorderSide(1, c["border"]),
                        shape=ft.RoundedRectangleBorder(radius=12),
                        padding=ft.Padding.symmetric(horizontal=12, vertical=7),
                    ),
                    on_click=lambda e, oid=order["id"]: cancel_order(oid),
                )
            )
        action_buttons.append(
            ft.IconButton(
                icon=ft.Icons.CLOSE,
                icon_size=18,
                icon_color=tc,
                tooltip="Fechar aviso",
                on_click=dismiss_completed_banner,
            )
        )

        completed_banner_content_ref.current.controls = [
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                wrap=True,
                spacing=10,
                controls=[
                    ft.Row(
                        spacing=8,
                        controls=[
                            ft.Icon(
                                ft.Icons.CANCEL if is_cancelled else ft.Icons.CHECK_CIRCLE,
                                color=c["purple"] if not is_dark else tc,
                                size=22,
                            ),
                            ft.Text(
                                banner_heading,
                                size=15,
                                weight=ft.FontWeight.BOLD,
                                color=tc,
                            ),
                        ],
                    ),
                    ft.Row(
                        spacing=8,
                        wrap=True,
                        controls=action_buttons,
                    ),
                ],
            ),
            ft.Text(
                banner_subtext,
                size=12,
                color=tc,
            ),
        ]

    def finish_order(e=None):
        nonlocal last_completed_order
        if not cart:
            show_message("Seu carrinho está vazio para finalizar o pedido.")
            return
        subtotal = sum(item["price"] for item in cart)
        final_val = get_final_total(subtotal)
        extra = f" em {installments}x" if selected_payment == "Cartão de Crédito" else ""
        order_record = {
            "id": len(orders) + 1001,
            "created_at": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "status": "Compra finalizada",
            "payment_method": selected_payment,
            "installments": installments,
            "total": final_val,
            "items": list(cart),
        }
        orders.append(order_record)
        last_completed_order = order_record
        cart.clear()
        rebuild_cart_view()
        rebuild_orders_view()
        show_message(
            f'Compra finalizada! Pedido #{order_record["id"]} com {selected_payment}{extra} ({money(final_val)}).'
        )

    def rebuild_cart_view():
        tc = txt_color()
        lc = logo_color()
        cart_panel.bgcolor = c["panel"]
        cart_panel.border = ft.Border.all(1, c["purple"])

        if cart_title_ref.current:
            cart_title_ref.current.color = tc
        if cart_icon_ref.current:
            cart_icon_ref.current.color = lc
        if payment_heading_ref.current:
            payment_heading_ref.current.color = tc
        if total_label_ref.current:
            total_label_ref.current.color = tc

        subtotal = sum(item["price"] for item in cart)
        cart_count.value = str(len(cart))
        cart_count.color = "#FFFFFF" if (selected_nav == "Carrinho" or is_dark) else tc
        orders_count.value = str(len(orders))
        orders_count.color = "#FFFFFF" if (selected_nav == "Pedidos" or is_dark) else tc
        update_payment_summary(subtotal)
        rebuild_completed_banner()

        if payment_options_row_ref.current:
            payment_options_row_ref.current.controls = build_payment_option_controls()

        if not cart_items_column_ref.current:
            return

        if not cart:
            empty_msg = (
                f'Carrinho vazio no momento. Último pedido: #{last_completed_order["id"]} ({last_completed_order["status"]}).'
                if last_completed_order
                else "Seu carrinho está vazio. Adicione produtos na loja para vê-los aqui."
            )
            cart_items_column_ref.current.controls = [
                ft.Container(
                    bgcolor=c["panel_2"],
                    border=ft.Border.all(1, c["border"]),
                    border_radius=12,
                    padding=18,
                    content=ft.Text(
                        empty_msg,
                        color=tc,
                        size=13,
                    ),
                )
            ]
            return

        rows: list[ft.Control] = []
        for idx, item in enumerate(cart):
            rows.append(
                ft.Container(
                    bgcolor=c["panel_2"],
                    border=ft.Border.all(1, c["border"]),
                    border_radius=12,
                    padding=12,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Row(
                                spacing=10,
                                controls=[
                                    ft.Text(item.get("icon", "✨"), size=24),
                                    ft.Column(
                                        spacing=2,
                                        controls=[
                                            ft.Text(
                                                item["name"],
                                                size=14,
                                                weight=ft.FontWeight.BOLD,
                                                color=tc,
                                            ),
                                            ft.Text(
                                                f'{item["category"]} • {item["detail"]}',
                                                size=12,
                                                color=tc,
                                            ),
                                        ],
                                    ),
                                ],
                            ),
                            ft.Row(
                                spacing=10,
                                controls=[
                                    ft.Text(
                                        money(item["price"]),
                                        size=14,
                                        weight=ft.FontWeight.BOLD,
                                        color=tc,
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.DELETE_OUTLINE,
                                        icon_color=tc,
                                        tooltip="Remover item",
                                        on_click=lambda e, i=idx: remove_from_cart(i),
                                    ),
                                ],
                            ),
                        ],
                    ),
                )
            )
        cart_items_column_ref.current.controls = rows

    def remove_from_cart(index: int):
        if 0 <= index < len(cart):
            removed = cart.pop(index)
            rebuild_cart_view()
            show_message(f'{removed["name"]} removido do carrinho.')

    def clear_cart():
        cart.clear()
        rebuild_cart_view()
        show_message("Carrinho limpo.")

    def add_to_cart(product: dict):
        cart.append(product)
        rebuild_cart_view()
        subtotal = sum(item["price"] for item in cart)
        show_message(
            f'{product["name"]} adicionado ao carrinho! ({len(cart)} item(ns) • Subtotal: {money(subtotal)})'
        )

    def about_category_card(title: str, subtitle: str) -> ft.Container:
        tc = txt_color()
        return ft.Container(
            width=220,
            height=104,
            bgcolor=c["panel_2"],
            border=ft.Border.all(1, c["border"]),
            border_radius=12,
            padding=12,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=4,
                controls=[
                    ft.Text(
                        title,
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        color=tc,
                        max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                    ft.Text(
                        subtitle,
                        size=12,
                        color=tc,
                        max_lines=2,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                ],
            ),
        )

    def build_about_cards():
        return [
            about_category_card("📚 Livros", "Clássicos, ficção científica e mistério."),
            about_category_card("⚛ Ciência", "Modelos, kits e astronomia."),
            about_category_card("🔬 Física", "Equipamentos físicos e óptica."),
            about_category_card("🎮 Geek", "Decoração, setup e colecionáveis."),
            about_category_card("🧸 Pelúcias", "Pelúcias macias e temáticas."),
            about_category_card("🌙 Acessórios", "Presilhas, pulseiras, anéis, chaveiros e broches."),
        ]

    about_panel = ft.Container(
        visible=False,
        bgcolor=c["panel"],
        border=ft.Border.all(1, c["purple"]),
        border_radius=18,
        padding=20,
        content=ft.Column(
            spacing=14,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Row(
                            spacing=10,
                            controls=[
                                ft.Icon(
                                    ft.Icons.STAR,
                                    ref=about_icon_ref,
                                    color="#FFFFFF",
                                    size=24,
                                ),
                                ft.Text(
                                    ref=about_title_ref,
                                    value="Sobre a MindNexus",
                                    size=20,
                                    weight=ft.FontWeight.BOLD,
                                    color="#FFFFFF",
                                ),
                            ],
                        ),
                        ft.Button(
                            content="Voltar aos produtos",
                            icon=ft.Icons.ARROW_BACK,
                            style=ft.ButtonStyle(
                                bgcolor=c["purple"],
                                color="#FFFFFF",
                                shape=ft.RoundedRectangleBorder(radius=14),
                                padding=ft.Padding.symmetric(horizontal=14, vertical=8),
                            ),
                            on_click=lambda e: select_nav_section("Início"),
                        ),
                    ],
                ),
                ft.Text(
                    ref=about_subtitle_ref,
                    value="Explore. Aprenda. Descubra.",
                    size=15,
                    italic=True,
                    color="#FFFFFF",
                ),
                ft.Text(
                    ref=about_desc_ref,
                    value=(
                        "A MindNexus reúne livros, ciência, física, cultura geek, pelúcias e acessórios "
                        "em um só lugar para mentes curiosas."
                    ),
                    size=14,
                    color="#FFFFFF",
                ),
                ft.Row(
                    ref=about_cards_row_ref,
                    wrap=True,
                    spacing=10,
                    run_spacing=10,
                    controls=build_about_cards(),
                ),
            ],
        ),
    )

    cart_panel = ft.Container(
        visible=False,
        bgcolor=c["panel"],
        border=ft.Border.all(1, c["purple"]),
        border_radius=18,
        padding=20,
        content=ft.Column(
            spacing=14,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    wrap=True,
                    spacing=10,
                    controls=[
                        ft.Row(
                            spacing=10,
                            controls=[
                                ft.Icon(
                                    ft.Icons.SHOPPING_CART,
                                    ref=cart_icon_ref,
                                    color="#FFFFFF",
                                    size=24,
                                ),
                                ft.Text(
                                    ref=cart_title_ref,
                                    value="Seu Carrinho",
                                    size=20,
                                    weight=ft.FontWeight.BOLD,
                                    color="#FFFFFF",
                                ),
                            ],
                        ),
                        ft.Row(
                            spacing=8,
                            wrap=True,
                            controls=[
                                ft.Button(
                                    content="Meus pedidos",
                                    icon=ft.Icons.RECEIPT_LONG,
                                    style=ft.ButtonStyle(
                                        bgcolor=c["panel_2"],
                                        color="#FFFFFF",
                                        side=ft.BorderSide(1, c["border"]),
                                        shape=ft.RoundedRectangleBorder(radius=14),
                                        padding=ft.Padding.symmetric(horizontal=12, vertical=8),
                                    ),
                                    on_click=lambda e: select_nav_section("Pedidos"),
                                ),
                                ft.Button(
                                    content="Limpar",
                                    icon=ft.Icons.DELETE_OUTLINE,
                                    style=ft.ButtonStyle(
                                        bgcolor=c["panel_2"],
                                        color="#FFFFFF",
                                        side=ft.BorderSide(1, c["border"]),
                                        shape=ft.RoundedRectangleBorder(radius=14),
                                        padding=ft.Padding.symmetric(horizontal=12, vertical=8),
                                    ),
                                    on_click=lambda e: clear_cart(),
                                ),
                                ft.Button(
                                    content="Continuar comprando",
                                    icon=ft.Icons.ARROW_BACK,
                                    style=ft.ButtonStyle(
                                        bgcolor=c["purple"],
                                        color="#FFFFFF",
                                        shape=ft.RoundedRectangleBorder(radius=14),
                                        padding=ft.Padding.symmetric(horizontal=14, vertical=8),
                                    ),
                                    on_click=lambda e: select_nav_section("Produtos"),
                                ),
                            ],
                        ),
                    ],
                ),
                ft.Container(
                    ref=completed_banner_ref,
                    visible=False,
                    bgcolor=c["panel_2"],
                    border=ft.Border.all(1.5, c["purple"]),
                    border_radius=14,
                    padding=14,
                    content=ft.Column(ref=completed_banner_content_ref, spacing=6, controls=[]),
                ),
                ft.Column(
                    ref=cart_items_column_ref,
                    spacing=10,
                    controls=[],
                ),
                ft.Divider(color=c["border"]),
                ft.Text(
                    ref=payment_heading_ref,
                    value="Forma de pagamento",
                    size=15,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
                ft.Row(
                    ref=payment_options_row_ref,
                    wrap=True,
                    spacing=10,
                    run_spacing=10,
                    controls=build_payment_option_controls(),
                ),
                installments_dropdown,
                payment_summary_text,
                ft.Divider(color=c["border"]),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    wrap=True,
                    spacing=12,
                    controls=[
                        ft.Column(
                            spacing=2,
                            controls=[
                                ft.Text(
                                    ref=total_label_ref,
                                    value="Total estimado",
                                    size=13,
                                    color="#FFFFFF",
                                ),
                                cart_total_text,
                            ],
                        ),
                        ft.Button(
                            content="Confirmar pagamento",
                            icon=ft.Icons.CHECK_CIRCLE,
                            style=ft.ButtonStyle(
                                bgcolor=c["purple"],
                                color="#FFFFFF",
                                shape=ft.RoundedRectangleBorder(radius=12),
                                padding=ft.Padding.symmetric(horizontal=16, vertical=10),
                            ),
                            on_click=finish_order,
                        ),
                    ],
                ),
            ],
        ),
    )

    def toggle_price_reveal(product_name: str, force_state: bool | None = None):
        if force_state is True:
            revealed_prices.add(product_name)
        elif force_state is False:
            revealed_prices.discard(product_name)
        else:
            if product_name in revealed_prices:
                revealed_prices.discard(product_name)
            else:
                revealed_prices.add(product_name)
        refresh_products()

    def on_card_pan_update(e: ft.DragUpdateEvent, product_name: str):
        if e.delta_x < -4 and product_name not in revealed_prices:
            toggle_price_reveal(product_name, True)
        elif e.delta_x > 4 and product_name in revealed_prices:
            toggle_price_reveal(product_name, False)

    def product_visual(product: dict) -> ft.Control:
        if product.get("image"):
            return ft.Image(
                src=product["image"],
                width=180,
                height=104,
                fit=ft.BoxFit.CONTAIN,
                error_content=ft.Text(product.get("icon", "✨"), size=46),
            )
        return ft.Text(product.get("icon", "✨"), size=46)

    def product_card(product: dict) -> ft.Control:
        tc = txt_color()
        is_revealed = product["name"] in revealed_prices
        rating_badge = get_rating_summary(product["name"])

        front_view = ft.Column(
            expand=True,
            spacing=5,
            controls=[
                ft.Container(
                    height=110,
                    bgcolor=c["card_img_bg"],
                    border_radius=12,
                    alignment=ft.Alignment.CENTER,
                    content=product_visual(product),
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            expand=True,
                            content=ft.Text(
                                product["name"],
                                size=15,
                                weight=ft.FontWeight.BOLD,
                                color=tc,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                        ),
                        ft.Text(
                            rating_badge,
                            size=11,
                            weight=ft.FontWeight.BOLD,
                            color=tc,
                        ),
                    ],
                ),
                ft.Text(
                    product.get("description", ""),
                    size=12,
                    color=tc,
                    max_lines=2,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
                ft.Text(
                    f'{product["category"]} • {product["detail"]}',
                    size=11,
                    color=tc,
                    max_lines=1,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
                ft.Container(expand=True),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=6,
                    controls=[
                        ft.Container(
                            expand=True,
                            padding=ft.Padding.symmetric(horizontal=8, vertical=7),
                            bgcolor=c["panel_2"],
                            border_radius=10,
                            border=ft.Border.all(1, c["border"]),
                            content=ft.Row(
                                spacing=4,
                                controls=[
                                    ft.Icon(ft.Icons.VISIBILITY, size=14, color=tc),
                                    ft.Text(
                                        "Preço",
                                        size=11,
                                        color=tc,
                                        weight=ft.FontWeight.W_500,
                                    ),
                                ],
                            ),
                        ),
                        ft.Button(
                            content="Detalhes",
                            style=ft.ButtonStyle(
                                bgcolor=c["panel_2"],
                                color=tc,
                                side=ft.BorderSide(1, c["purple"]),
                                shape=ft.RoundedRectangleBorder(radius=10),
                                padding=ft.Padding.symmetric(horizontal=9, vertical=6),
                            ),
                            on_click=lambda e, p=product: open_product_detail(p),
                        ),
                    ],
                ),
            ],
        )

        price_view = ft.Container(
            expand=True,
            bgcolor=c["panel_2"],
            border_radius=12,
            border=ft.Border.all(1, c["purple"]),
            padding=10,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=6,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text(rating_badge, size=11, color=tc),
                            ft.IconButton(
                                icon=ft.Icons.VISIBILITY_OFF,
                                icon_size=16,
                                icon_color=tc,
                                tooltip="Esconder preço",
                                on_click=lambda e, name=product["name"]: toggle_price_reveal(name, False),
                            ),
                        ],
                    ),
                    ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=2,
                        controls=[
                            ft.Text(
                                product["name"],
                                size=14,
                                weight=ft.FontWeight.BOLD,
                                color=tc,
                                text_align=ft.TextAlign.CENTER,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Text(
                                money(product["price"]),
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=tc,
                            ),
                            ft.Text(
                                product.get("description", ""),
                                size=11,
                                color=tc,
                                text_align=ft.TextAlign.CENTER,
                                max_lines=2,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                        ],
                    ),
                    ft.Column(
                        spacing=6,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                spacing=6,
                                controls=[
                                    ft.Button(
                                        content="Detalhes",
                                        style=ft.ButtonStyle(
                                            bgcolor=c["panel"],
                                            color=tc,
                                            side=ft.BorderSide(1, c["border"]),
                                            shape=ft.RoundedRectangleBorder(radius=9),
                                            padding=ft.Padding.symmetric(horizontal=8, vertical=5),
                                        ),
                                        on_click=lambda e, p=product: open_product_detail(p),
                                    ),
                                    ft.Button(
                                        content="Avaliar",
                                        icon=ft.Icons.STAR_BORDER,
                                        style=ft.ButtonStyle(
                                            bgcolor=c["panel"],
                                            color=tc,
                                            side=ft.BorderSide(1, c["border"]),
                                            shape=ft.RoundedRectangleBorder(radius=9),
                                            padding=ft.Padding.symmetric(horizontal=8, vertical=5),
                                        ),
                                        on_click=lambda e, name=product["name"]: open_product_reviews(name),
                                    ),
                                ],
                            ),
                            ft.Button(
                                content="Adicionar ao carrinho",
                                icon=ft.Icons.SHOPPING_CART,
                                style=ft.ButtonStyle(
                                    bgcolor=c["purple"],
                                    color="#FFFFFF",
                                    shape=ft.RoundedRectangleBorder(radius=9),
                                    padding=ft.Padding.symmetric(horizontal=10, vertical=6),
                                ),
                                on_click=lambda e, p=product: add_to_cart(p),
                            ),
                        ],
                    ),
                ],
            ),
        )

        return ft.GestureDetector(
            on_pan_update=lambda e, name=product["name"]: on_card_pan_update(e, name),
            on_tap=lambda e, name=product["name"]: toggle_price_reveal(name),
            content=ft.Container(
                width=220,
                height=268,
                bgcolor=c["panel"],
                border=ft.Border.all(1, c["purple"] if is_revealed else c["border"]),
                border_radius=16,
                padding=11,
                content=price_view if is_revealed else front_view,
            ),
        )

    def refresh_products():
        tc = txt_color()
        query = (search_field.value or "").strip().lower()
        filtered = [
            p for p in PRODUCTS
            if (selected_category == "Todos" or p["category"] == selected_category)
            and (
                query in p["name"].lower()
                or query in p["detail"].lower()
                or query in p["description"].lower()
                or query in p["category"].lower()
            )
        ]
        product_area.controls = [product_card(p) for p in filtered]
        if not filtered:
            product_area.controls = [
                ft.Container(
                    padding=20,
                    content=ft.Text("Nenhum produto encontrado.", color=tc, size=14),
                )
            ]
        page.update()

    def choose_category(category: str):
        nonlocal selected_category, selected_nav
        selected_category = category
        if selected_nav in ("Sobre", "Carrinho", "Pedidos", "Avaliações", "Perfil", "Detalhes"):
            selected_nav = "Produtos"
            sync_section_visibility()
            rebuild_nav()
        rebuild_categories()
        refresh_products()
        show_message(f"Categoria selecionada: {category}")

    def sync_section_visibility():
        is_about = selected_nav == "Sobre"
        is_cart = selected_nav == "Carrinho"
        is_orders = selected_nav == "Pedidos"
        is_reviews = selected_nav == "Avaliações"
        is_profile = selected_nav == "Perfil"
        is_detail = selected_nav == "Detalhes"
        about_panel.visible = is_about
        cart_panel.visible = is_cart
        orders_panel.visible = is_orders
        reviews_panel.visible = is_reviews
        profile_panel.visible = is_profile
        product_detail_panel.visible = is_detail
        if store_sections_ref.current:
            store_sections_ref.current.visible = not (
                is_about or is_cart or is_orders or is_reviews or is_profile or is_detail
            )

    def select_nav_section(section: str):
        nonlocal selected_nav, selected_category
        selected_nav = section
        sync_section_visibility()

        if section == "Produtos":
            selected_category = "Todos"
            rebuild_categories()
            refresh_products()
            show_message("Mostrando todos os produtos da MindNexus.")
        elif section == "Carrinho":
            rebuild_cart_view()
            show_message("Seção do carrinho aberta.")
        elif section == "Pedidos":
            rebuild_orders_view()
            show_message("Histórico de pedidos aberto.")
        elif section == "Sobre":
            show_message("Seção Sobre aberta.")
        elif section == "Perfil":
            rebuild_profile_panel()
            show_message("Perfil do usuário aberto.")
        else:
            refresh_products()
            show_message("Você está na página inicial.")

        rebuild_nav()
        page.update()

    search_field.on_change = lambda e: refresh_products()

    def nav_item(icon, label, badge: ft.Control | None = None, action=None):
        tc = txt_color()
        is_selected = selected_nav == label
        row_controls = [
            ft.Icon(icon, color="#FFFFFF" if is_selected else tc, size=20),
            ft.Text(
                label,
                color="#FFFFFF" if is_selected else tc,
                size=14,
                weight=ft.FontWeight.BOLD if is_selected else ft.FontWeight.NORMAL,
            ),
        ]
        if badge is not None:
            if isinstance(badge, ft.Text):
                badge.color = "#FFFFFF" if (is_selected or is_dark) else tc
            row_controls.append(badge)

        return ft.Container(
            bgcolor=c["purple"] if is_selected else None,
            border_radius=12,
            padding=ft.Padding.symmetric(horizontal=14, vertical=12),
            on_click=action,
            content=ft.Row(spacing=12, controls=row_controls),
        )

    def build_nav_controls():
        return [
            nav_item(
                ft.Icons.HOME,
                "Início",
                action=lambda e: select_nav_section("Início"),
            ),
            nav_item(
                ft.Icons.SHOPPING_BAG,
                "Produtos",
                action=lambda e: select_nav_section("Produtos"),
            ),
            nav_item(
                ft.Icons.SHOPPING_CART,
                "Carrinho",
                badge=cart_count,
                action=lambda e: select_nav_section("Carrinho"),
            ),
            nav_item(
                ft.Icons.RECEIPT_LONG,
                "Pedidos",
                badge=orders_count,
                action=lambda e: select_nav_section("Pedidos"),
            ),
            nav_item(
                ft.Icons.INFO,
                "Sobre",
                action=lambda e: select_nav_section("Sobre"),
            ),
        ]

    def rebuild_nav():
        if nav_container_ref.current:
            nav_container_ref.current.controls = build_nav_controls()

    def category_card(icon: str, label: str):
        tc = txt_color()
        is_selected = selected_category == label
        return ft.Container(
            width=136,
            height=80,
            bgcolor=c["panel_2"] if is_selected else c["panel"],
            border=ft.Border.all(
                1.5 if is_selected else 1,
                c["purple"] if is_selected else c["border"],
            ),
            border_radius=15,
            padding=8,
            on_click=lambda e, c_label=label: choose_category(c_label),
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=4,
                controls=[
                    ft.Text(icon, color=tc, size=21),
                    ft.Text(
                        label,
                        color=tc,
                        size=13,
                        weight=ft.FontWeight.BOLD,
                    ),
                ],
            ),
        )

    def build_category_controls():
        return [
            category_card("✨", "Todos"),
            category_card("📖", "Livros"),
            category_card("⚛", "Ciência"),
            category_card("🔬", "Física"),
            category_card("🎮", "Geek"),
            category_card("🧸", "Pelúcias"),
            category_card("🌙", "Acessórios"),
        ]

    def rebuild_categories():
        if category_row_ref.current:
            category_row_ref.current.controls = build_category_controls()

    def build_sidebar() -> ft.Container:
        tc = txt_color()
        return ft.Container(
            ref=sidebar_ref,
            width=235,
            bgcolor=c["sidebar"],
            padding=14,
            content=ft.Column(
                expand=True,
                spacing=8,
                controls=[
                    ft.Container(
                        padding=ft.Padding.only(top=4, bottom=8),
                        content=ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=4,
                            controls=[
                                build_brand_logo(),
                                ft.Text(
                                    "Explore. Aprenda. Descubra.",
                                    color=tc,
                                    size=11,
                                    italic=True,
                                ),
                            ],
                        ),
                    ),
                    ft.Divider(color=c["border"]),
                    ft.Column(
                        ref=nav_container_ref,
                        spacing=6,
                        controls=build_nav_controls(),
                    ),
                    ft.Container(expand=True),
                    ft.Divider(color=c["border"]),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Row(
                                spacing=6,
                                controls=[
                                    ft.Icon(ft.Icons.NIGHTLIGHT_ROUND, color=tc, size=18),
                                    ft.Text("Modo escuro", color=tc, size=12),
                                ],
                            ),
                            ft.Switch(
                                value=is_dark,
                                active_color=c["purple"],
                                scale=0.8,
                                on_change=lambda e: full_toggle_dark_mode(e),
                            ),
                        ],
                    ),
                ],
            ),
        )

    def build_main_area() -> ft.Container:
        tc = txt_color()
        topbar_avatar_icon.color = tc
        topbar_name_text.value = user_name
        topbar_name_text.color = tc

        topbar = ft.Row(
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                search_field,
                ft.Container(
                    bgcolor=c["panel"],
                    border=ft.Border.all(
                        1, c["purple"] if selected_nav == "Perfil" else c["border"]
                    ),
                    border_radius=20,
                    padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                    tooltip="Abrir perfil do usuário",
                    on_click=open_profile_panel,
                    content=ft.Row(
                        spacing=8,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            topbar_avatar_icon,
                            topbar_name_text,
                        ],
                    ),
                ),
            ],
        )

        hero = ft.Container(
            border_radius=18,
            border=ft.Border.all(1, c["hero_border"]),
            padding=ft.Padding.symmetric(horizontal=18, vertical=13),
            bgcolor=c["hero_bg"],
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=12,
                controls=[
                    ft.Column(
                        spacing=3,
                        controls=[
                            ft.Text("MindNexus", size=26, weight=ft.FontWeight.BOLD, color=tc),
                            ft.Text("Explore. Aprenda. Descubra.", size=13, color=tc, italic=True),
                            ft.Text(
                                "Livros, ciência, física, cultura geek, pelúcias e acessórios para mentes curiosas.",
                                size=12,
                                color=tc,
                            ),
                        ],
                    ),
                    ft.Container(
                        width=84,
                        alignment=ft.Alignment.CENTER,
                        content=ft.Icon(ft.Icons.BOOK, size=56, color=tc),
                    ),
                ],
            ),
        )

        categories = ft.Row(
            ref=category_row_ref,
            wrap=True,
            spacing=10,
            run_spacing=10,
            controls=build_category_controls(),
        )

        store_sections = ft.Column(
            ref=store_sections_ref,
            spacing=12,
            visible=selected_nav not in ("Sobre", "Carrinho", "Pedidos", "Avaliações", "Perfil", "Detalhes"),
            controls=[
                hero,
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    wrap=True,
                    controls=[
                        ft.Text("Explore por categoria", size=18, weight=ft.FontWeight.BOLD, color=tc),
                        ft.Text("Escolha seu universo", size=12, color=tc),
                    ],
                ),
                categories,
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    wrap=True,
                    controls=[
                        ft.Text("Produtos em destaque", size=18, weight=ft.FontWeight.BOLD, color=tc),
                        ft.Text("Arraste ou clique no card para ver o preço e avaliar", size=12, color=tc),
                    ],
                ),
                product_area,
            ],
        )

        main_content = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=12,
            controls=[
                topbar,
                profile_panel,
                about_panel,
                cart_panel,
                orders_panel,
                product_detail_panel,
                reviews_panel,
                store_sections,
                status_text,
            ],
        )

        return ft.Container(
            ref=main_container_ref,
            expand=True,
            bgcolor=c["bg"],
            padding=ft.Padding.only(left=18, top=16, bottom=16, right=20),
            content=main_content,
        )

    def sync_panel_texts(panel: ft.Container, color_hex: str):
        if isinstance(panel.content, ft.Column):
            for ctrl in panel.content.controls:
                if isinstance(ctrl, ft.Text):
                    ctrl.color = color_hex
                elif isinstance(ctrl, ft.Row):
                    for item in ctrl.controls:
                        if isinstance(item, ft.Text):
                            item.color = color_hex
                        elif isinstance(item, ft.Icon):
                            item.color = color_hex
                        elif isinstance(item, ft.Column):
                            for sub in item.controls:
                                if isinstance(sub, ft.Text):
                                    sub.color = color_hex

    def rebuild_ui():
        if root_row_ref.current:
            root_row_ref.current.controls = [
                build_sidebar(),
                build_main_area(),
            ]

    def full_toggle_dark_mode(e):
        nonlocal is_dark, c
        is_dark = bool(e.control.value)
        c = DARK_THEME if is_dark else LIGHT_THEME
        tc = txt_color()
        lc = logo_color()
        page.bgcolor = c["bg"]
        page.theme_mode = ft.ThemeMode.DARK if is_dark else ft.ThemeMode.LIGHT

        search_field.bgcolor = c["panel"]
        search_field.border_color = c["border"]
        search_field.focused_border_color = c["purple"]
        search_field.color = tc
        search_field.hint_style = ft.TextStyle(color=tc)
        topbar_avatar_icon.color = tc
        topbar_name_text.value = user_name
        topbar_name_text.color = tc
        status_text.color = tc
        cart_count.color = "#FFFFFF" if (selected_nav == "Carrinho" or is_dark) else tc
        orders_count.color = "#FFFFFF" if (selected_nav == "Pedidos" or is_dark) else tc
        if cart_title_ref.current:
            cart_title_ref.current.color = tc
        if cart_icon_ref.current:
            cart_icon_ref.current.color = lc
        if payment_heading_ref.current:
            payment_heading_ref.current.color = tc
        if total_label_ref.current:
            total_label_ref.current.color = tc
        if about_title_ref.current:
            about_title_ref.current.color = tc
        if about_subtitle_ref.current:
            about_subtitle_ref.current.color = tc
        if about_desc_ref.current:
            about_desc_ref.current.color = tc
        if about_icon_ref.current:
            about_icon_ref.current.color = lc

        about_panel.bgcolor = c["panel"]
        about_panel.border = ft.Border.all(1, c["purple"])
        sync_panel_texts(about_panel, tc)
        if about_cards_row_ref.current:
            about_cards_row_ref.current.controls = build_about_cards()

        cart_panel.bgcolor = c["panel"]
        cart_panel.border = ft.Border.all(1, c["purple"])
        sync_panel_texts(cart_panel, tc)

        orders_panel.bgcolor = c["panel"]
        orders_panel.border = ft.Border.all(1, c["purple"])

        reviews_panel.bgcolor = c["panel"]
        reviews_panel.border = ft.Border.all(1, c["purple"])
        sync_panel_texts(reviews_panel, tc)

        profile_panel.bgcolor = c["panel"]
        profile_panel.border = ft.Border.all(1, c["purple"])

        rebuild_ui()
        rebuild_cart_view()
        rebuild_orders_view()
        rebuild_profile_panel()
        rebuild_reviews_panel()
        rebuild_detail_panel()
        refresh_products()
        show_message("Modo escuro ativado." if is_dark else "Modo claro ativado.")
        page.update()

    page.add(
        ft.Row(
            ref=root_row_ref,
            expand=True,
            spacing=0,
            controls=[
                build_sidebar(),
                build_main_area(),
            ],
        )
    )

    rebuild_cart_view()
    rebuild_orders_view()
    refresh_products()


if __name__ == "__main__":
    ft.run(main, assets_dir="assets")