# Filmu un spēļu katalogs v0.1 (A variants - Rich)
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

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
    tabula = Table(title="Katalogs")
    tabula.add_column("Nr.", justify="center")
    tabula.add_column("Nosaukums")
    tabula.add_column("Tips")
    tabula.add_column("Žanrs")
    tabula.add_column("Vērtējums")
    tabula.add_column("Statuss")

    # Nepilnīga tabula (trūkst Nr., žanrs, statuss un krāsas)
    for idx, i in enumerate(katalogs, start=1):
        tabula.add_row(str(idx), i["nosaukums"], i["tips"], i["zanrs"], str(i["vertejums"]), i["statuss"])

    console.print(tabula)

console.print(Panel("FILMU UN SPĒĻU KATALOGS v0.1", style="bold cyan"))

while True:
    print("1 - viss, 2 - jauns, 3 - beigt")
    x = input("Ko gribi darīt? ")

    if x == "1":
        paradit()
    elif x == "2":
        n = input("nosaukums: ").capitalize()

        #   Tips
        t = input("Tips (Filma / Spēle): ").capitalize()
        while True:
            if t == "Filma" or t == "Spēle":
                break
            console.print("[red]Lūdzu ieraksti 'Filma' vai 'Spēle'![/red]")
            t = input("Tips (Filma / Spēle): ").capitalize()
        # Izvēlas atbilstošo žanru
        if t == "Filma":
            atļautie_zanri = filmu_zanri
        else:
            atļautie_zanri = spelu_zanri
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
        while True:
            s = input("Statuss (Pabeigts / Plānots): ").capitalize()
            if s == "Pabeigts" or s == "Plānots":
                break
            console.print("[red]Lūdzu ieraksti 'Pabeigts' vai 'Plānots'![/red]")


        
        katalogs.append({"nosaukums": n, "tips": t, "zanrs": z, "vertejums": v, "statuss": s})
        console.print("[green]Ieraksts veiksmīgi pievienots![/green]")

        
    elif x == "3":
        break