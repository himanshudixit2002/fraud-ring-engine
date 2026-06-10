import torch
import torch.nn.functional as F
from torch_geometric.nn import GATConv

class FraudGATModel(torch.nn.Module):
