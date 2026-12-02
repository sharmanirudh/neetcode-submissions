# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        data = ""
        queue = deque([root])
        
        while queue:
            node = queue.popleft()
            val_str = int(node.val) if node is not None else "null"
            data += f",{val_str}"
            if not node:
                continue
            queue.append(node.left)
            queue.append(node.right)

        return data[1:]

    def parse_node(self, node_str: str) -> TreeNode:
        return TreeNode(int(node_str) if node_str != "null" else None)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        data = data.split(",")
        node_hash = {}
        start = None

        for i in range(len(data)):
            node_hash[i] = node_hash.get(i) or self.parse_node(data[i])
            if i == 0:
                start = root
            if 2*i + 1 < len(data):
                node_hash[2*i + 1] = node_hash.get(2*i + 1) or self.parse_node(data[2*i + 1])
            if 2*i + 2 < len(data):
                node_hash[2*i + 2] = node_hash.get(2*i + 2) or self.parse_node(data[2*i + 2])
        
        return start
