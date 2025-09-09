
# Explorando Fundamentos de Cibersegurança com Desafios de Código em Python

# Simulação de Enumeração de Serviços em um Servidor

# Dicionário que mapeia números de portas aos serviços correspondentes
port_services = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    6379: "Redis"
}


# Função que realiza a enumeração de serviços
def enumerate_services(ports):
    services = []

    for port in ports:
        if port in port_services:
            services.append(port_services[port])
        else:
            services.append("Desconhecido")

    return services


# Função principal que lida com a entrada do usuário e exibe o resultado
def main():
    ports_input = input()

    # Converte a string de entrada para lista de inteiros
    ports = [int(port.strip()) for port in ports_input.split(",")]

    # Chama a função de enumeração
    services = enumerate_services(ports)

    print(services)


if __name__ == "__main__":
    main()
