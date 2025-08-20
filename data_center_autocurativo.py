import random
import time
import logging

# Configura o sistema de logging
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[
                        logging.FileHandler("autonomic_dc.log"),
                        logging.StreamHandler()
                    ])

class Server:
    def __init__(self, server_id):
        self.server_id = server_id
        self.cpu_usage = random.uniform(0.1, 0.7)
        self.disk_temp = random.randint(30, 50)
        self.io_latency = random.randint(50, 150)
        self.status = "healthy"

    def monitor_metrics(self):
        """Simula a flutuação das métricas do servidor."""
        self.cpu_usage = max(0.0, min(1.0, self.cpu_usage + random.uniform(-0.1, 0.1)))
        self.disk_temp += random.randint(-5, 5)
        self.io_latency += random.randint(-15, 15)

class DataCenter:
    def __init__(self, num_servers=5):
        self.servers = [Server(f"Server-{i+1}") for i in range(num_servers)]
        self.actions_log = []

    def run_health_check(self):
        """Monitora todos os servidores e analisa suas métricas."""
        self.actions_log.clear()
        
        for server in self.servers:
            server.monitor_metrics()
            
            # Analisa as métricas para detectar problemas
            if server.cpu_usage > 0.9:
                server.status = "critical"
                self.actions_log.append({
                    "server_id": server.server_id,
                    "problem": "CPU sobrecarregada",
                    "action": "migrar carga de trabalho para outro servidor"
                })
            elif server.disk_temp > 70:
                server.status = "warning"
                self.actions_log.append({
                    "server_id": server.server_id,
                    "problem": "Temperatura do disco alta",
                    "action": "diminuir carga de trabalho ou ativar resfriamento"
                })
            elif server.io_latency > 250:
                server.status = "warning"
                self.actions_log.append({
                    "server_id": server.server_id,
                    "problem": "Latência de I/O alta",
                    "action": "analisar disco ou migrar dados"
                })
            else:
                server.status = "healthy"

    def execute_actions(self):
        """Executa as ações recomendadas com base na análise."""
        if not self.actions_log:
            logging.info("✔️ Análise concluída. Nenhuma ação de auto-remediação necessária.")
            return

        for action in self.actions_log:
            logging.warning(f"🚨 Problema detectado em {action['server_id']}: {action['problem']}. Executando ação: '{action['action']}'.")
            
            # Lógica para simular a execução da ação (diminui as métricas)
            target_server = next((s for s in self.servers if s.server_id == action['server_id']), None)
            if target_server:
                if "migrar carga" in action['action']:
                    target_server.cpu_usage -= 0.3
                    logging.info(f"Carga de trabalho de {target_server.server_id} reduzida. CPU atual: {target_server.cpu_usage:.2f}")
                if "ativar resfriamento" in action['action']:
                    target_server.disk_temp -= 10
                    logging.info(f"Resfriamento ativado. Temperatura do disco de {target_server.server_id} agora em {target_server.disk_temp}°C")

def main():
    print("=== Data Center Auto-Curativo Ativado ===\n")
    data_center = DataCenter(num_servers=3)
    
    # Simula o funcionamento do data center
    for cycle in range(10):
        print(f"\n--- Ciclo de Monitoramento #{cycle + 1} ---")
        
        # Simula um problema aleatório para testar a auto-remediação
        if cycle == 3:
            problem_server = random.choice(data_center.servers)
            problem_server.cpu_usage = 1.0 # Simula uma sobrecarga
            logging.error(f"Simulando problema CRÍTICO de sobrecarga em {problem_server.server_id}.")
        if cycle == 6:
            problem_server = random.choice(data_center.servers)
            problem_server.disk_temp = 80 # Simula um superaquecimento
            logging.error(f"Simulando problema de TEMPERATURA em {problem_server.server_id}.")

        data_center.run_health_check()
        data_center.execute_actions()
        
        # Exibe o status atual do data center
        for server in data_center.servers:
            print(f"  {server.server_id}: Status={server.status}, CPU={server.cpu_usage:.2%}, Temp={server.disk_temp}°C, Latency={server.io_latency}ms")
            
        time.sleep(2)

if __name__ == "__main__":
    main()