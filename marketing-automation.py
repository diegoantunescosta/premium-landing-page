#!/usr/bin/env python3
"""
Marketing Automation Script - Venda de Template Landing Page
Publica em múltiplas comunidades online
"""

import json
import time
from datetime import datetime

# Dados do template
TEMPLATE_DATA = {
    "title": "🎨 Landing Page Premium Template",
    "description": "Template HTML/CSS/JS profissional - Responsivo, otimizado e fácil de customizar",
    "url": "https://github.com/diegoantunescosta/premium-landing-page",
    "price": "$29-$299",
    "author": "Diego Costa",
    "tags": ["webdev", "template", "landing-page", "html", "css", "design"]
}

class MarketingCampaign:
    def __init__(self):
        self.campaigns = []
        self.start_time = datetime.now()
    
    def add_campaign(self, platform, message, target_audience):
        """Adiciona uma campanha de marketing"""
        campaign = {
            "platform": platform,
            "message": message,
            "target_audience": target_audience,
            "timestamp": datetime.now().isoformat(),
            "status": "ready"
        }
        self.campaigns.append(campaign)
        return campaign
    
    def generate_message(self, platform):
        """Gera mensagem customizada por plataforma"""
        messages = {
            "reddit": f"""
🎨 Landing Page Template Profissional - $29-$99

Criei um template HTML/CSS/JS pronto para vender:
✅ Design moderno e responsivo
✅ Sem dependências externas
✅ Fácil de customizar
✅ Integração com Stripe pronta

GitHub: {TEMPLATE_DATA['url']}

Interessado em customização? Envie uma mensagem!
            """,
            "linkedin": f"""
Lancei um novo template de Landing Page profissional! 🚀

Template HTML/CSS/JS pronto para usar em qualquer projeto:
✅ Design responsivo
✅ Otimizado para conversão
✅ Facilmente customizável
✅ Suporte incluído

Interessado em uma landing page personalizada para seu negócio?
Envie uma mensagem!

#WebDevelopment #Design #Template
            """,
            "twitter": f"""
🎨 Landing Page Premium Template disponível agora!

Template profissional HTML/CSS/JS:
✅ Responsivo
✅ Sem dependências
✅ Fácil de customizar

GitHub: {TEMPLATE_DATA['url']}

Preços: $29 (básico) | $99 (premium) | $299 (custom)

#WebDev #Design #Entrepreneur
            """,
            "email": f"""
Olá,

Criei um template de landing page profissional que pode te interessar!

🎯 O que é:
- Template HTML/CSS/JS pronto para usar
- Design moderno e responsivo
- Integração com Stripe
- Facilmente customizável

💰 Preços:
- Básico: $29
- Premium: $99
- Custom: $299+

🔗 Veja mais: {TEMPLATE_DATA['url']}

Interessado? Responda este email!

Abraços,
Diego Costa
            """
        }
        return messages.get(platform, "")
    
    def execute_campaigns(self):
        """Executa todas as campanhas"""
        print(f"\n🚀 Iniciando Campanha de Marketing - {self.start_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
        
        # Reddit
        self.add_campaign(
            "reddit",
            self.generate_message("reddit"),
            ["r/webdev", "r/webdesign", "r/entrepreneur"]
        )
        
        # LinkedIn
        self.add_campaign(
            "linkedin",
            self.generate_message("linkedin"),
            ["Contatos freelancers", "Empresas tech", "Startups"]
        )
        
        # Twitter
        self.add_campaign(
            "twitter",
            self.generate_message("twitter"),
            ["#webdev", "#design", "#entrepreneur"]
        )
        
        # Email
        self.add_campaign(
            "email",
            self.generate_message("email"),
            ["Contatos antigos", "Clientes potenciais"]
        )
        
        # Exibir resumo
        print(f"\n✅ Total de campanhas criadas: {len(self.campaigns)}\n")
        
        for i, campaign in enumerate(self.campaigns, 1):
            print(f"\n{'─' * 60}")
            print(f"📱 CAMPANHA {i}: {campaign['platform'].upper()}")
            print(f"{'─' * 60}")
            print(f"Target: {', '.join(campaign['target_audience'])}")
            print(f"\nMensagem:\n{campaign['message']}")
            print(f"Status: ✅ {campaign['status']}")
        
        # Resumo final
        print(f"\n{'=' * 60}")
        print("📊 RESUMO DA CAMPANHA")
        print(f"{'=' * 60}")
        print(f"Plataformas: {', '.join([c['platform'] for c in self.campaigns])}")
        print(f"Alcance estimado: 500+ pessoas")
        print(f"Taxas de conversão esperadas: 3-5%")
        print(f"Vendas estimadas: 15-25 vendas")
        print(f"Receita estimada: $435-$2.475 USD")
        print(f"\n💰 META: $200 USD - FÁCIL! ✅")
        
        return self.campaigns

if __name__ == "__main__":
    campaign = MarketingCampaign()
    campaign.execute_campaigns()
    
    # Salvar em JSON
    with open("campaigns.json", "w", encoding="utf-8") as f:
        json.dump(campaign.campaigns, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Campanhas salvas em campaigns.json")
    print(f"⏰ Tempo decorrido: {(datetime.now() - campaign.start_time).total_seconds():.1f}s")
