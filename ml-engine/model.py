import torch
import torch.nn.functional as F
from torch_geometric.nn import GATConv

class FraudGATModel(torch.nn.Module):
    def __init__(self, in_channels, hidden_channels, out_channels, heads=2):
        super(FraudGATModel, self).__init__()
        # GAT Convolution layers
        self.conv1 = GATConv(in_channels, hidden_channels, heads=heads, concat=True)
        self.conv2 = GATConv(hidden_channels * heads, out_channels, heads=1, concat=False)

    def forward(self, x, edge_index):
        # First Graph Attention Layer
        x = self.conv1(x, edge_index)
        x = F.elu(x)
        x = F.dropout(x, p=0.4, training=self.training)
        
        # Second Graph Attention Layer
        x = self.conv2(x, edge_index)
        
        return x
