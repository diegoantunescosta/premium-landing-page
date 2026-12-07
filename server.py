#!/usr/bin/env python3
"""
Servidor de Vendas - Landing Page Premium Template
Integração Stripe real para receber pagamentos
"""

import os
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import stripe

# Configuração Stripe (usar chave real em produção)
stripe.api_key = os.environ.get("STRIPE_SECRET_KEY", "sk_test_exemplo")

class RequestHandler(BaseHTTPRequestHandler):
    
    def do_GET(self):
        """Servir páginas estáticas"""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            with open("landing-premium-template.html", "r", encoding="utf-8") as f:
                self.wfile.write(f.read().encode())
        
        elif parsed_path.path == "/checkout":
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            with open("checkout.html", "r", encoding="utf-8") as f:
                self.wfile.write(f.read().encode())
        
        elif parsed_path.path == "/status":
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            status = {
                "server": "online",
                "stripe": "connected" if stripe.api_key.startswith("sk_") else "not configured",
                "version": "1.0.0",
                "products": [
                    {"name": "Template Básico", "price": 29},
                    {"name": "Template Premium", "price": 99},
                    {"name": "Template Pro", "price": 299}
                ]
            }
            self.wfile.write(json.dumps(status).encode())
        
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        """Processar checkout"""
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length).decode("utf-8")
        
        if self.path == "/api/checkout":
            try:
                data = json.loads(body)
                email = data.get("email", "")
                product = data.get("product", "premium")
                
                prices = {
                    "basic": 2900,  # $29 em cents
                    "premium": 9900,  # $99 em cents
                    "pro": 29900  # $299 em cents
                }
                
                price = prices.get(product, 9900)
                
                # Criar Checkout Session no Stripe
                session = stripe.checkout.Session.create(
                    payment_method_types=["card"],
                    line_items=[{
                        "price_data": {
                            "currency": "usd",
                            "product_data": {
                                "name": "Landing Page Premium Template",
                                "description": f"Template {product.capitalize()} - HTML/CSS/JS profissional"
                            },
                            "unit_amount": price,
                        },
                        "quantity": 1,
                    }],
                    mode="payment",
                    success_url="https://example.com/success",
                    cancel_url="https://example.com/cancel",
                    customer_email=email,
                )
                
                self.send_response(200)
                self.send_header("Content-type", "application/json")
                self.end_headers()
                
                response = {
                    "success": True,
                    "session_id": session.id,
                    "url": session.url,
                    "email": email,
                    "product": product,
                    "amount": price / 100
                }
                
                self.wfile.write(json.dumps(response).encode())
                
                # Log da transação
                print(f"✅ Checkout criado: {email} - ${price/100}")
            
            except Exception as e:
                self.send_response(400)
                self.send_header("Content-type", "application/json")
                self.end_headers()
                error = {"success": False, "error": str(e)}
                self.wfile.write(json.dumps(error).encode())
        
        else:
            self.send_response(404)
            self.end_headers()
    
    def log_message(self, format, *args):
        """Log customizado"""
        print(f"[{self.client_address[0]}] {format % args}")

def start_server(port=8888):
    """Inicia o servidor"""
    server = HTTPServer(("0.0.0.0", port), RequestHandler)
    print(f"\n🚀 Servidor de Vendas iniciado!")
    print(f"📍 URL: http://localhost:{port}/")
    print(f"🛒 Checkout: http://localhost:{port}/checkout")
    print(f"📊 Status: http://localhost:{port}/status")
    print(f"\n⏸️  Pressione Ctrl+C para parar\n")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n✅ Servidor finalizado")
        server.shutdown()

if __name__ == "__main__":
    PORT = int(os.environ.get("PORT", 8888))
    start_server(PORT)
