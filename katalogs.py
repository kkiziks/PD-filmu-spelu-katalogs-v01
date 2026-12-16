# Filmu un spēļu katalogs v0.1 (A variants - Rich)
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console(width=120)

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

# Atsevišķi žanru saraksti filmām un spēlēm
filmu_zanri = [
    "Action", "Adventure", "Animation", "Biography", "Comedy",
    "Crime", "Documentary", "Drama", "Family", "Fantasy",
    "Historical", "Horror", "Musical", "Mystery", "Romance",
    "Sci-Fi", "Thriller", "War", "Western"
]

spelu_zanri = [
    "Action", "Adventure", "Battle Royale", "Fighting", "Horror",
    "Indie", "MOBA", "Open World", "Platformer", "Puzzle",
    "Racing", "Rhythm", "Roguelike", "RPG", "Sandbox",
    "Sci-Fi", "Shooter", "Simulation", "Sports", "Stealth",
    "Strategy", "Survival", "Visual Novel"
]


def paradit():

    tabula = Table(
        title="🎬 FILMU UN SPĒĻU KATALOGS 🎮",
        title_style="bold yellow",
        box=box.ROUNDED,
        header_style="bold cyan",
        border_style="bright_blue",
        show_lines=True
    )

    tabula.add_column("Nr.", justify="center", style="dim", width=4)
    tabula.add_column("Nosaukums", style="bold white", width=25)
    tabula.add_column("Tips", justify="center", width=12)
    tabula.add_column("Žanrs", style="italic", width=15)
    tabula.add_column("Vērtējums", justify="center", width=12)
    tabula.add_column("Statuss", justify="center", width=15)

    # Tabula
    for idx, i in enumerate(katalogs, start=1):
        # Tipa krāsojums un ikonas
        if i["tips"] == "Filma":
            tips_format = "[cyan]🎬 Filma[/cyan]"
        else:
            tips_format = "[magenta]🎮 Spēle[/magenta]"

        # Statusa krāsojums un ikonas
        if i["statuss"] == "Pabeigts":
            statuss_format = "[green]✔ Pabeigts[/green]"
        else:
            statuss_format = "[yellow]⏳ Plānots[/yellow]"

        # Vērtējuma formatējums ar krāsām un zvaigznītēm
        v = i["vertejums"]
        if v == 0:
            vert_format = "[dim]–[/dim]"
        elif v >= 8:
            vert_format = f"[bold green]{v}/10 ⭐[/bold green]"
        elif v >= 5:
            vert_format = f"[yellow]{v}/10 ⭐[/yellow]"
        else:
            vert_format = f"[red]{v}/10 ⭐[/red]"

        tabula.add_row(
            str(idx), 
            i["nosaukums"], 
            tips_format, 
            i["zanrs"], 
            vert_format, 
            statuss_format
        )

    console.print(tabula)



def iegut_tipu(teksts="Tips (Filma / Spēle): "):
    while True:
        t = input(teksts).capitalize()
        if t in ["Filma", "Spēle"]:
            return t
        console.print("[red]Lūdzu ieraksti 'Filma' vai 'Spēle'![/red]")

def iegut_statusu(teksts="Statuss (Pabeigts / Plānots): "):
    while True:
        s = input(teksts).capitalize()
        if s in ["Pabeigts", "Plānots"]:
            return s
        console.print("[red]Lūdzu ieraksti 'Pabeigts' vai 'Plānots'![/red]")


console.print(Panel("FILMU UN SPĒĻU KATALOGS v1.0", style="bold cyan"))

while True:
    print("\n1 - Viss katalogs, 2 - Jauns ieraksts, 3 - Rediģēt, 4 - Dzēst, 5 - Beigt")
    x = input("Ko gribi darīt? ")

    if x == "1":
        paradit()

    elif x == "2":

        # Nosaukums
        n = input("nosaukums: ").capitalize()

        #   Tips
        t = iegut_tipu()
        
        # Izvēlas atbilstošo žanru
        atļautie_zanri = filmu_zanri if t == "Filma" else spelu_zanri

        # Žanrs
        console.print(f"[cyan]Pieejamie žanri ({t.lower()}m):[/cyan] {', '.join(atļautie_zanri)}")
        while True:
            z_ievade = input("Žanrs: ").strip().lower()
            atrastais_zanrs = next((item for item in atļautie_zanri if item.lower() == z_ievade), None)
            
            if atrastais_zanrs:
                z = atrastais_zanrs
                break
            console.print("[red]Šāds žanrs nav sarakstā! Izvēlies kādu no augstāk minētajiem.[/red]")

        # Vērtējums
        while True:
            try:
                v = int(input("Vērtējums (0-10): "))
                if 0 <= v <= 10:
                    break
                console.print("[red]Vērtējumam jābūt robežās no 0 līdz 10![/red]")
            except ValueError:
                console.print("[red]Lūdzu, ievadi veselu skaitli![/red]")

        # Statuss
        s = iegut_statusu()


        
        katalogs.append({"nosaukums": n, "tips": t, "zanrs": z, "vertejums": v, "statuss": s})
        console.print("[green]Ieraksts veiksmīgi pievienots![/green]")

        
    elif x == "3":
        paradit()

        if not katalogs:
            console.print("[yellow]Katalogs ir tukšs![/yellow]")
            continue

        try:
            indekss = int(input("Ievadi ieraksta Nr., kuru vēlies rediģēt: ")) - 1
            if 0 <= indekss < len(katalogs):
                item = katalogs[indekss]
                console.print(f"[cyan]Rediģē ierakstu: {item['nosaukums']} ({item['tips']})[/cyan]")
                console.print("[dim]Padoms: Ja nevēlies mainīt kādu lauku, vienkārši nospied Enter.[/dim]")
                
                # Nosaukums
                jauns_n = input(f"Nosaukums [{item['nosaukums']}]: ").strip()
                if jauns_n:
                    item['nosaukums'] = jauns_n.capitalize()
                
                # Tips
                jauns_t_input = input(f"Tips (Filma / Spēle) [{item['tips']}]: ").strip().capitalize()
                if jauns_t_input:
                    if jauns_t_input in ["Filma", "Spēle"]:
                        item['tips'] = jauns_t_input
                    else:
                        console.print("[red]Nederīgs tips! Saglabāts iepriekšējais.[/red]")
                
                # Žanrs
                atļautie_zanri = filmu_zanri if item['tips'] == "Filma" else spelu_zanri
                console.print(f"Pieejamie žanri: {', '.join(atļautie_zanri)}")
                jauns_z = input(f"Žanrs [{item['zanrs']}]: ").strip()
                if jauns_z:
                    atrastais = next((i for i in atļautie_zanri if i.lower() == jauns_z.lower()), None)
                    if atrastais:
                        item['zanrs'] = atrastais
                    else:
                        console.print("[red]Šāds žanrs nav sarakstā! Saglabāts iepriekšējais.[/red]")
                    
                # Vērtējums
                while True:
                    jauns_v = input(f"Vērtējums (0-10) [{item['vertejums']}]: ").strip()
                    if not jauns_v:
                        break
                    try:
                        v_sk = int(jauns_v)
                        if 0 <= v_sk <= 10:
                            item['vertejums'] = v_sk
                            break
                        console.print("[red]Jābūt robežās no 0 līdz 10![/red]")
                    except ValueError:
                        console.print("[red]Lūdzu, ievadi veselu skaitli![/red]")
                        
                # Statuss
                jauns_s = input(f"Statuss (Pabeigts / Plānots) [{item['statuss']}]: ").strip().capitalize()
                if jauns_s:
                    if jauns_s in ["Pabeigts", "Plānots"]:
                        item['statuss'] = jauns_s
                    else:
                        console.print("[red]Jābūt 'Pabeigts' vai 'Plānots'! Saglabāts iepriekšējais.[/red]")
                    
                console.print("[green]Ieraksts veiksmīgi atjaunināts![/green]")
            else:
                console.print("[red]Šāds numurs neeksistē![/red]")
        except ValueError:
            console.print("[red]Lūdzu, ievadi derīgu skaitli![/red]")


    elif x == "4":
        paradit()
        if not katalogs:
            console.print("[yellow]Katalogs ir tukšs![/yellow]")
            continue
        try:
            indekss = int(input("Ievadi ieraksta Nr., kuru vēlies dzēst: ")) - 1
            if 0 <= indekss < len(katalogs):
                dzestais = katalogs.pop(indekss)
                console.print(f"[green]Ieraksts '{dzestais['nosaukums']}' veiksmīgi dzēsts![/green]")
            else:
                console.print("[red]Šāds numurs neeksistē![/red]")
        except ValueError:
            console.print("[red]Lūdzu, ievadi derīgu skaitli![/red]")


    elif x=="5":
        break