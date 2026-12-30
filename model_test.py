from model.model import Model


def main():
    m = Model()
    m.build_graph(6, 240000)
    m.find_optimal_playlist(898, 20, 2)
    print(m.optimum_playlist)


main()