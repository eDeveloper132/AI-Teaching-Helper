import dns.resolver
import sys

def get_atlas_nodes(domain):
    print(f"Resolving nodes for {domain}...")
    try:
        # Use a reliable resolver (Cloudflare) to bypass local DNS issues
        resolver = dns.resolver.Resolver()
        resolver.nameservers = ['1.1.1.1', '8.8.8.8']
        
        srv_records = resolver.resolve(f"_mongodb._tcp.{domain}", "SRV")
        nodes = []
        for record in srv_records:
            # record.target is usually something like cluster0-shard-00-00.abc.mongodb.net.
            target = str(record.target).rstrip('.')
            nodes.append(f"{target}:{record.port}")
        
        return nodes
    except Exception as e:
        print(f"Error resolving SRV: {e}")
        return None

if __name__ == "__main__":
    domain = "clusterbidm.dabqxpp.mongodb.net"
    nodes = get_atlas_nodes(domain)
    if nodes:
        print("\nSUCCESS! Found Atlas Nodes:")
        for node in nodes:
            print(f" - {node}")
        
        # Construct standard connection string
        # Format: mongodb://user:pass@node1,node2,node3/db?ssl=true&replicaSet=...&authSource=admin
        user = "ilyas"
        passw = "0336Ilyas111"
        node_str = ",".join(nodes)
        
        # We need the replica set name. Usually it's the first part of the domain + "-shard-0"
        # but Atlas also provides it in the SRV options. 
        # For now, let's just print the nodes.
    else:
        print("\nFAILED to resolve Atlas nodes via 1.1.1.1. This usually means:")
        print("1. Your internet connection is blocked.")
        print("2. The cluster name is incorrect.")
        print("3. MongoDB Atlas is undergoing maintenance.")
