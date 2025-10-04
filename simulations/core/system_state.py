class SystemState:
    def __init__(self, time):
        self.time = time
        self.nodes = []
        self.token_count = {}
        self.nodes_rtt = {}
