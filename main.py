import networkx as nx
import json
import matplotlib.pyplot as plt


def translate(d):
    with open("translations.txt", "r", encoding="utf8") as translations_data:
        translations = json.load(translations_data)
        output = {}
        for key in d:
            if key in translations:
                translated = translations[key].title()
            else:
                translated = key.title()
                print(f"Missing translations for {key.title()}")

            output[translated] = []
            for item in d[key]:
                if item in translations:
                    output[translated].append(translations[item].title())
                else:
                    output[translated].append(item.title())
                    print(f"Missing translations for {item.title()}")
    return output


def main():
    with open("Borders.json", "r") as borders_data:
        borders = json.load(borders_data)
        borders = translate(borders)
        countries = list(borders.keys())

    graph = nx.Graph(borders)
    nx.draw(graph, pos=nx.fruchterman_reingold_layout(graph), with_labels=True)
    plt.show()
    target = "Polska"
    while 1:
        guess = input("Wpisz nazwę strzelanego kraju:\n").title()
        if guess == "New Game":
            input_str = input("Wpisz nazwę kraju docelowego:\n").title()
            if graph.has_node(input_str):
                target = input_str
                print(f"Ustawiono kraj docelowy na {target}")
            else:
                print(f"Nie ma kraju {input_str} w grafie.")
            continue

        try:
            print(f'Odległość między {target} a {guess} wynosi {len(nx.shortest_path(graph, target=target, source=guess)) - 1}\t\t\t\tDroga: {nx.shortest_path(graph, target=target, source=guess)}\n')
        except nx.NetworkXNoPath:
            print(f"Brak ścieżki między {target} a {guess}")
        except:
            print(f"Niewłaściwe państwo {guess}")


if __name__ == '__main__':
    main()

