
import requests
from rich.console import Console
from rich.table import Table
from rich.progress import track
import time

# Inicializa o console da Rich
console = Console()

# Lista de sites para monitorar
SITES = [
    "https://www.google.com",
    "https://www.github.com",
    "https://www.python.org",
    "https://link-que-nao-existe-123.com"
]

def verificar_sites():
    # Cria a tabela
    tabela = Table(title="[bold blue]Monitor de Status HTTP[/bold blue]")
    tabela.add_column("Site", style="cyan")
    tabela.add_column("Status", justify="center")
    tabela.add_column("Mensagem", style="white")

    console.print("\n[yellow]Iniciando verificação...[/yellow]")

    # O 'track' cria uma barra de progresso automática durante o loop
    for url in track(SITES, description="Processando..."):
        try:
            resposta = requests.get(url, timeout=5)
            
            if resposta.status_code == 200:
                status = "[bold green]ONLINE[/bold green]"
                msg = f"Código {resposta.status_code}"
            else:
                status = "[bold yellow]ALERTA[/bold yellow]"
                msg = f"Código {resposta.status_code}"
                
        except requests.exceptions.RequestException:
            # Caso o site esteja fora do ar ou o link seja inválido
            status = "[bold red]OFFLINE[/bold red]"
            msg = "Falha na conexão"

        tabela.add_row(url, status, msg)
        time.sleep(0.5) # Pequena pausa para vermos a barra de progresso

    console.print("\n") # Pula uma linha
    console.print(tabela)

if __name__ == "__main__":
    verificar_sites()