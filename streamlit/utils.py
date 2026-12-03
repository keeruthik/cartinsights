STATE_MAPPING = {
    'AC': 'Acre', 'AL': 'Alagoas', 'AP': 'Amapá', 'AM': 'Amazonas', 'BA': 'Bahia', 'CE': 'Ceará', 
    'DF': 'Distrito Federal', 'ES': 'Espírito Santo', 'GO': 'Goiás', 'MA': 'Maranhão', 'MT': 'Mato Grosso', 
    'MS': 'Mato Grosso do Sul', 'MG': 'Minas Gerais', 'PA': 'Pará', 'PB': 'Paraíba', 'PR': 'Paraná', 
    'PE': 'Pernambuco', 'PI': 'Piauí', 'RJ': 'Rio de Janeiro', 'RN': 'Rio Grande do Norte', 'RS': 'Rio Grande do Sul', 
    'RO': 'Rondônia', 'RR': 'Roraima', 'SC': 'Santa Catarina', 'SP': 'São Paulo', 'SE': 'Sergipe', 'TO': 'Tocantins'
}

LOGO_SVG = '<svg width="40" height="40" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg"><rect width="40" height="40" rx="10" fill="#4A90E2"/><path d="M12 14H28L26 28H14L12 14Z" stroke="white" stroke-width="2" stroke-linejoin="round"/><path d="M16 14V11C16 8.79086 17.7909 7 20 7C22.2091 7 24 8.79086 24 11V14" stroke="white" stroke-width="2" stroke-linecap="round"/><path d="M17 19L19 21L23 17" stroke="#2ECC71" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

CUSTOM_CSS = """
    <style>
    .stApp { background-color: #F8F9FA; font-family: 'Inter', sans-serif; }
    header[data-testid="stHeader"] { background-color: #4A90E2 !important; }
    header[data-testid="stHeader"] * { color: #ffffff !important; }
    .navbar-brand { position: fixed; top: 10px; left: 50%; transform: translateX(-50%); font-size: 18px; font-weight: 700; color: #ffffff !important; z-index: 999999; display: flex; align-items: center; gap: 12px; pointer-events: none; }
    .nav-badge { background-color: #2ECC71; color: white !important; font-size: 11px; padding: 3px 8px; border-radius: 12px; font-weight: 600; text-transform: uppercase; }
    section[data-testid="stSidebar"] { background-color: #EBF3FC !important; border-right: 1px solid #D1E0F0; }
    section[data-testid="stSidebar"] div[data-baseweb="select"] > div, section[data-testid="stSidebar"] div[data-testid="stDateInput"] input { background-color: #ffffff !important; border: 1px solid #B0C4DE !important; color: #1F2937 !important; }
    .logo-container { display: flex; align-items: center; gap: 15px; margin-bottom: 25px; padding-bottom: 15px; border-bottom: 2px solid #4A90E2; }
    .logo-text { font-size: 22px; font-weight: 800; color: #1F2937; margin: 0; }
    .logo-subtext { font-size: 13px; color: #4A90E2; font-weight: 600; margin: 0; }
    .sidebar-footer { position: fixed; bottom: 20px; left: 20px; font-size: 12px; color: #6B7280; }
    .status-dot { height: 10px; width: 10px; background-color: #2ECC71; border-radius: 50%; display: inline-block; margin-right: 6px; }
    div[data-testid="metric-container"] { background-color: #ffffff; border: 1px solid #E5E7EB; padding: 20px; border-radius: 12px; border-left: 6px solid #4A90E2; box-shadow: 0 4px 6px rgba(0,0,0,0.02); }
    div[data-testid="metric-container"]:hover { transform: translateY(-2px); box-shadow: 0 6px 12px rgba(0,0,0,0.05); }
    .stTabs [data-baseweb="tab"] { height: 50px; background-color: transparent; font-weight: 600; color: #6B7280; }
    .stTabs [aria-selected="true"] { color: #4A90E2 !important; border-bottom: 3px solid #4A90E2 !important; }
    </style>
"""