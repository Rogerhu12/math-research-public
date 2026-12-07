#include "single_enneper_world_oracle.hpp"

int main(int argc, char **argv) {
    if (argc != 6) {
        throw std::runtime_error("expected source sites, hard representatives, barrier count, new cubes and binary output");
    }
    DenseOracle oracle(argv[1], argv[2], std::stoi(argv[3]));
    cap_cones(oracle, argv[4], argv[5]);
}
