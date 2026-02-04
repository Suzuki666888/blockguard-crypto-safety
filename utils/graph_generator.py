"""
Graph generation utilities for fund flow visualization.
Creates interactive network graphs for blockchain transaction analysis.
"""

import networkx as nx
import plotly.graph_objects as go
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Any
import hashlib
import random
import math

class GraphGenerator:
    """
    Generates interactive network graphs for blockchain fund flow analysis.
    """
    
    def __init__(self):
        """Initialize the graph generator."""
        self.node_colors = {
            'root': '#FF4B4B',      # Red for root node
            'high_risk': '#FF6B6B', # Light red for high risk
            'medium_risk': '#FFD93D', # Yellow for medium risk
            'low_risk': '#6BCF7F',   # Green for low risk
            'exchange': '#4DABF7',   # Blue for exchanges
            'contract': '#9775FA'    # Purple for contracts
        }
        
        self.chain_colors = {
            'Ethereum': '#627EEA',
            'BSC': '#F3BA2F', 
            'Arbitrum': '#28A0F0',
            'Polygon': '#8247E5',
            'Solana': '#00FFA3'
        }
    
    def generate_fund_flow_graph(
        self, 
        root_address: str, 
        depth: int = 3, 
        min_amount: float = 1000.0,
        time_window: int = 30,
        analysis_type: str = "bidirectional"
    ) -> Tuple[nx.DiGraph, Dict, go.Scatter, go.Scatter]:
        """
        Generate an interactive fund flow graph.
        
        Args:
            root_address (str): Starting address for analysis
            depth (int): Number of hops to explore
            min_amount (float): Minimum transaction amount to include
            time_window (int): Time window in days
            analysis_type (str): Type of analysis (forward_trace, backward_trace, bidirectional)
            
        Returns:
            Tuple of (NetworkX graph, positions, edge trace, node trace)
        """
        # Create directed graph
        G = nx.DiGraph()
        
        # Generate graph structure
        nodes, edges = self._generate_graph_data(
            root_address, depth, min_amount, time_window, analysis_type
        )
        
        # Add nodes and edges to graph
        for node_id, node_data in nodes.items():
            G.add_node(node_id, **node_data)
        
        for edge in edges:
            G.add_edge(edge['source'], edge['target'], **edge['data'])
        
        # Calculate layout
        pos = self._calculate_layout(G, root_address)
        
        # Create plotly traces
        edge_trace = self._create_edge_trace(G, pos)
        node_trace = self._create_node_trace(G, pos, root_address)
        
        return G, pos, edge_trace, node_trace
    
    def _generate_graph_data(
        self,
        root_address: str,
        depth: int,
        min_amount: float,
        time_window: int,
        analysis_type: str
    ) -> Tuple[Dict, List]:
        """Generate nodes and edges for the graph."""
        nodes = {}
        edges = []
        
        # Seed for deterministic results
        seed = int(hashlib.md5(root_address.encode()).hexdigest()[:8], 16)
        np.random.seed(seed % 2**31)
        
        # Add root node
        nodes[root_address] = self._create_node_data(root_address, is_root=True)
        
        # Generate connected addresses
        current_addresses = [root_address]
        
        for level in range(depth):
            next_addresses = []
            
            for addr in current_addresses:
                # Generate connections for this address
                num_connections = np.random.poisson(3) + 1
                num_connections = min(num_connections, 8)  # Limit connections
                
                for i in range(num_connections):
                    # Generate new address
                    new_addr = self._generate_address(addr, level, i)
                    
                    if new_addr not in nodes:
                        nodes[new_addr] = self._create_node_data(new_addr)
                        next_addresses.append(new_addr)
                    
                    # Generate transaction
                    transaction = self._generate_transaction(
                        addr, new_addr, min_amount, time_window, analysis_type
                    )
                    
                    if transaction['amount'] >= min_amount:
                        edges.append(transaction)
            
            current_addresses = next_addresses
            
            # Limit total nodes to prevent performance issues
            if len(nodes) > 50:
                break
        
        return nodes, edges
    
    def _create_node_data(self, address: str, is_root: bool = False) -> Dict:
        """Create node data with risk assessment."""
        # Generate deterministic node properties
        addr_hash = int(hashlib.md5(address.encode()).hexdigest()[:8], 16)
        np.random.seed(addr_hash % 2**31)
        
        # Risk assessment
        risk_score = np.random.randint(0, 101)
        
        # Node type classification
        if is_root:
            node_type = 'root'
        elif address.lower().startswith('0xc') or '0000000' in address:
            node_type = 'contract'
        elif risk_score > 90:
            node_type = 'exchange'  # Assume high-activity nodes are exchanges
        else:
            if risk_score >= 70:
                node_type = 'high_risk'
            elif risk_score >= 40:
                node_type = 'medium_risk'
            else:
                node_type = 'low_risk'
        
        # Transaction statistics
        tx_count = np.random.poisson(20) + 1
        total_volume = np.random.lognormal(8, 1.5)
        
        return {
            'address': address,
            'risk_score': risk_score,
            'node_type': node_type,
            'transaction_count': int(tx_count),
            'total_volume': float(total_volume),
            'chain': np.random.choice(['Ethereum', 'BSC', 'Arbitrum', 'Polygon', 'Solana']),
            'last_active': datetime.now() - timedelta(hours=np.random.randint(1, 168))
        }
    
    def _generate_address(self, parent_addr: str, level: int, index: int) -> str:
        """Generate a new blockchain address."""
        # Create deterministic but varied addresses
        combined = f"{parent_addr}{level}{index}"
        addr_hash = hashlib.sha256(combined.encode()).hexdigest()
        return f"0x{addr_hash[:40]}"
    
    def _generate_transaction(
        self,
        source: str,
        target: str,
        min_amount: float,
        time_window: int,
        analysis_type: str
    ) -> Dict:
        """Generate transaction data between two addresses."""
        # Deterministic transaction properties
        tx_hash = hashlib.sha256(f"{source}{target}".encode()).hexdigest()
        tx_seed = int(tx_hash[:8], 16)
        np.random.seed(tx_seed % 2**31)
        
        # Transaction amount (log-normal distribution)
        amount = max(np.random.lognormal(7, 1.2), min_amount * 0.5)
        
        # Transaction timestamp
        hours_ago = np.random.randint(1, time_window * 24)
        timestamp = datetime.now() - timedelta(hours=hours_ago)
        
        # Risk score for the transaction
        risk_score = np.random.randint(0, 101)
        
        # Chain selection
        chain = np.random.choice(['Ethereum', 'BSC', 'Arbitrum', 'Polygon'], 
                               p=[0.4, 0.3, 0.2, 0.1])
        
        return {
            'source': source,
            'target': target,
            'data': {
                'amount': amount,
                'timestamp': timestamp,
                'tx_hash': f"0x{tx_hash[:64]}",
                'risk_score': risk_score,
                'chain': chain,
                'gas_used': np.random.randint(21000, 200000),
                'gas_price': np.random.uniform(10, 100)
            }
        }
    
    def _calculate_layout(self, G: nx.DiGraph, root_address: str) -> Dict:
        """Calculate node positions for visualization."""
        try:
            # Use spring layout with root node fixed
            pos = nx.spring_layout(
                G, 
                k=2, 
                iterations=50,
                fixed=[root_address] if root_address in G.nodes() else None,
                pos={root_address: (0, 0)} if root_address in G.nodes() else None
            )
        except:
            # Fallback to circular layout
            pos = nx.circular_layout(G)
        
        # Scale positions for better visualization
        for node in pos:
            pos[node] = (pos[node][0] * 3, pos[node][1] * 3)
        
        return pos
    
    def _create_edge_trace(self, G: nx.DiGraph, pos: Dict) -> go.Scatter:
        """Create plotly trace for edges."""
        edge_x = []
        edge_y = []
        edge_info = []
        
        for edge in G.edges(data=True):
            x0, y0 = pos[edge[0]]
            x1, y1 = pos[edge[1]]
            
            edge_x.extend([x0, x1, None])
            edge_y.extend([y0, y1, None])
            
            # Edge information for hover
            edge_data = edge[2]
            info = (f"From: {edge[0][:10]}...<br>"
                   f"To: {edge[1][:10]}...<br>"
                   f"Amount: ${edge_data.get('amount', 0):,.2f}<br>"
                   f"Risk Score: {edge_data.get('risk_score', 0)}<br>"
                   f"Chain: {edge_data.get('chain', 'Unknown')}<br>"
                   f"Time: {edge_data.get('timestamp', 'Unknown')}")
            edge_info.append(info)
        
        edge_trace = go.Scatter(
            x=edge_x, y=edge_y,
            line=dict(width=1, color='#888'),
            hoverinfo='none',
            mode='lines'
        )
        
        return edge_trace
    
    def _create_node_trace(self, G: nx.DiGraph, pos: Dict, root_address: str) -> go.Scatter:
        """Create plotly trace for nodes."""
        node_x = []
        node_y = []
        node_text = []
        node_color = []
        node_size = []
        node_info = []
        
        for node in G.nodes(data=True):
            node_id = node[0]
            node_data = node[1]
            
            x, y = pos[node_id]
            node_x.append(x)
            node_y.append(y)
            
            # Node color based on type and risk
            if node_id == root_address:
                color = self.node_colors['root']
                size = 20
            else:
                node_type = node_data.get('node_type', 'low_risk')
                color = self.node_colors.get(node_type, self.node_colors['low_risk'])
                
                # Size based on transaction volume
                volume = node_data.get('total_volume', 1000)
                size = min(max(8, math.log(volume) * 2), 25)
            
            node_color.append(color)
            node_size.append(size)
            
            # Node label
            label = f"{node_id[:8]}..."
            node_text.append(label)
            
            # Node hover information
            risk_score = node_data.get('risk_score', 0)
            tx_count = node_data.get('transaction_count', 0)
            volume = node_data.get('total_volume', 0)
            chain = node_data.get('chain', 'Unknown')
            
            info = (f"Address: {node_id}<br>"
                   f"Risk Score: {risk_score}<br>"
                   f"Transactions: {tx_count:,}<br>"
                   f"Total Volume: ${volume:,.2f}<br>"
                   f"Chain: {chain}<br>"
                   f"Type: {node_data.get('node_type', 'unknown')}")
            node_info.append(info)
        
        node_trace = go.Scatter(
            x=node_x, y=node_y,
            mode='markers+text',
            hoverinfo='text',
            hovertext=node_info,
            text=node_text,
            textposition="middle center",
            marker=dict(
                color=node_color,
                size=node_size,
                line=dict(width=2, color='white')
            )
        )
        
        return node_trace
    
    def generate_scenario_graph(self, scenario_type: str) -> Tuple[nx.DiGraph, Dict, go.Scatter, go.Scatter]:
        """
        Generate predefined scenario graphs.
        
        Args:
            scenario_type (str): Type of scenario to generate
            
        Returns:
            Tuple of graph components
        """
        if scenario_type == "money_laundering":
            return self._generate_money_laundering_scenario()
        elif scenario_type == "flash_loan":
            return self._generate_flash_loan_scenario()
        elif scenario_type == "cross_chain":
            return self._generate_cross_chain_scenario()
        else:
            # Default to simple graph
            return self.generate_fund_flow_graph("0x1234567890abcdef" * 2 + "12345678")
    
    def _generate_money_laundering_scenario(self) -> Tuple[nx.DiGraph, Dict, go.Scatter, go.Scatter]:
        """Generate a money laundering pattern scenario."""
        G = nx.DiGraph()
        
        # Money laundering pattern: Placement -> Layering -> Integration
        addresses = {
            'source': "0xa1b2c3d4e5f6789012345678901234567890abcd",  # Source of illicit funds
            'mixer1': "0xb2c3d4e5f6789012345678901234567890abcde1",   # Mixer service 1
            'mixer2': "0xc3d4e5f6789012345678901234567890abcde12",   # Mixer service 2
            'layer1': "0xd4e5f6789012345678901234567890abcde123",   # Layering address 1
            'layer2': "0xe5f6789012345678901234567890abcde1234",   # Layering address 2
            'layer3': "0xf6789012345678901234567890abcde12345",   # Layering address 3
            'exchange': "0x67890123456789012345678901234567890abcd", # Exchange address
            'final': "0x789012345678901234567890123456789012345"      # Final destination
        }
        
        # Add nodes with specific properties
        for addr_type, address in addresses.items():
            risk_score = 90 if addr_type == 'source' else (80 if 'mixer' in addr_type else 60)
            G.add_node(address, 
                      address=address,
                      risk_score=risk_score,
                      node_type='high_risk' if risk_score >= 70 else 'medium_risk',
                      label=addr_type.title())
        
        # Add edges with transaction flow
        transactions = [
            ('source', 'mixer1', 1000000),    # Placement
            ('mixer1', 'layer1', 950000),     # Start layering
            ('layer1', 'mixer2', 920000),     # More mixing
            ('mixer2', 'layer2', 880000),     # Continue layering
            ('layer2', 'layer3', 850000),     # More layering
            ('layer3', 'exchange', 820000),   # Move to exchange
            ('exchange', 'final', 800000)     # Integration/clean exit
        ]
        
        for source_type, target_type, amount in transactions:
            source_addr = addresses[source_type]
            target_addr = addresses[target_type]
            
            G.add_edge(source_addr, target_addr,
                      amount=amount,
                      timestamp=datetime.now() - timedelta(hours=random.randint(1, 24)),
                      risk_score=85,
                      chain='Ethereum')
        
        # Calculate positions
        pos = nx.spring_layout(G, k=3, iterations=50)
        
        # Create traces
        edge_trace = self._create_edge_trace(G, pos)
        node_trace = self._create_node_trace(G, pos, addresses['source'])
        
        return G, pos, edge_trace, node_trace
    
    def _generate_flash_loan_scenario(self) -> Tuple[nx.DiGraph, Dict, go.Scatter, go.Scatter]:
        """Generate a flash loan attack scenario."""
        G = nx.DiGraph()
        
        addresses = {
            'attacker': "0xdeadbeef123456789012345678901234567890ab",
            'aave': "0x7d2768de32b0b80b7a3454c06bdac94a69ddc7a9",      # Aave lending pool
            'uniswap': "0x7a250d5630b4cf539739df2c5dacb4c659f2488d",   # Uniswap router
            'sushiswap': "0xd9e1ce17f2641f24ae83637ab66a2cca9c378b9f", # SushiSwap router
            'victim_pool': "0x1234567890123456789012345678901234567890"
        }
        
        # Add nodes
        for addr_type, address in addresses.items():
            risk_score = 95 if addr_type == 'attacker' else 20
            G.add_node(address,
                      address=address,
                      risk_score=risk_score,
                      node_type='high_risk' if risk_score >= 70 else 'low_risk',
                      label=addr_type.replace('_', ' ').title())
        
        # Flash loan attack flow
        transactions = [
            ('attacker', 'aave', 0),           # Flash loan borrow (0 collateral)
            ('aave', 'attacker', 10000000),    # 10M flash loan
            ('attacker', 'uniswap', 5000000),  # Manipulate price on Uniswap
            ('attacker', 'victim_pool', 5000000), # Exploit victim pool
            ('victim_pool', 'attacker', 7500000), # Extract profit from exploit
            ('attacker', 'sushiswap', 7500000),   # Arbitrage on SushiSwap
            ('sushiswap', 'attacker', 12500000),  # Receive arbitrage profit
            ('attacker', 'aave', 10000000)        # Repay flash loan
        ]
        
        for i, (source_type, target_type, amount) in enumerate(transactions):
            source_addr = addresses[source_type]
            target_addr = addresses[target_type]
            
            G.add_edge(source_addr, target_addr,
                      amount=amount,
                      timestamp=datetime.now() - timedelta(seconds=8-i),  # All within seconds
                      risk_score=90,
                      chain='Ethereum',
                      tx_type='flash_loan_attack')
        
        pos = nx.circular_layout(G)
        edge_trace = self._create_edge_trace(G, pos)
        node_trace = self._create_node_trace(G, pos, addresses['attacker'])
        
        return G, pos, edge_trace, node_trace
    
    def _generate_cross_chain_scenario(self) -> Tuple[nx.DiGraph, Dict, go.Scatter, go.Scatter]:
        """Generate a cross-chain suspicious activity scenario."""
        G = nx.DiGraph()
        
        addresses = {
            'eth_source': "0x1111111111111111111111111111111111111111",
            'eth_bridge': "0x2222222222222222222222222222222222222222",
            'bsc_bridge': "0x3333333333333333333333333333333333333333",
            'bsc_mixer': "0x4444444444444444444444444444444444444444",
            'poly_bridge': "0x5555555555555555555555555555555555555555",
            'arb_final': "0x6666666666666666666666666666666666666666"
        }
        
        chains = {
            'eth_source': 'Ethereum',
            'eth_bridge': 'Ethereum',
            'bsc_bridge': 'BSC',
            'bsc_mixer': 'BSC',
            'poly_bridge': 'Polygon',
            'arb_final': 'Arbitrum'
        }
        
        # Add nodes
        for addr_type, address in addresses.items():
            chain = chains[addr_type]
            risk_score = 85 if 'mixer' in addr_type else 60
            
            G.add_node(address,
                      address=address,
                      risk_score=risk_score,
                      node_type='high_risk' if risk_score >= 70 else 'medium_risk',
                      chain=chain,
                      label=f"{addr_type.replace('_', ' ').title()} ({chain})")
        
        # Cross-chain transaction flow
        transactions = [
            ('eth_source', 'eth_bridge', 1000000, 'Ethereum'),
            ('eth_bridge', 'bsc_bridge', 980000, 'BSC'),      # Bridge to BSC
            ('bsc_bridge', 'bsc_mixer', 960000, 'BSC'),       # Mix on BSC
            ('bsc_mixer', 'poly_bridge', 940000, 'Polygon'),  # Bridge to Polygon
            ('poly_bridge', 'arb_final', 920000, 'Arbitrum')  # Final destination
        ]
        
        for source_type, target_type, amount, chain in transactions:
            source_addr = addresses[source_type]
            target_addr = addresses[target_type]
            
            G.add_edge(source_addr, target_addr,
                      amount=amount,
                      timestamp=datetime.now() - timedelta(hours=random.randint(1, 12)),
                      risk_score=75,
                      chain=chain,
                      tx_type='cross_chain')
        
        pos = nx.spring_layout(G, k=2)
        edge_trace = self._create_edge_trace(G, pos)
        node_trace = self._create_node_trace(G, pos, addresses['eth_source'])
        
        return G, pos, edge_trace, node_trace

    def export_graph_data(self, G: nx.DiGraph, format_type: str = 'json') -> str:
        """
        Export graph data in various formats.
        
        Args:
            G (nx.DiGraph): NetworkX graph
            format_type (str): Export format ('json', 'csv', 'gexf')
            
        Returns:
            str: Exported data as string
        """
        if format_type == 'json':
            return nx.node_link_data(G)
        elif format_type == 'gexf':
            return nx.write_gexf(G)
        else:
            # Default to CSV format for edges
            edges_data = []
            for edge in G.edges(data=True):
                edge_data = {
                    'source': edge[0],
                    'target': edge[1],
                    **edge[2]
                }
                edges_data.append(edge_data)
            
            df = pd.DataFrame(edges_data)
            return df.to_csv(index=False)
