# BGP HIJACKING SIMULATION

import ipaddress
from dataclasses import dataclass

# =====================================================
LEGITIMATE_AS = 65001
TRANSIT_AS = 65002
ATTACKER_AS = 65099

LEGITIMATE_PREFIX = "203.0.113.0/24"
ATTACKER_SUBPREFIX = "203.0.113.0/25"

# ROUTE DATA STRUCTURE
# =====================================================
@dataclass
class Route:
    prefix: str
    origin_as: int
    as_path: tuple
    local_pref: int
    source: str

# ROA CONFIGURATION
# =====================================================
ROA = {
    "prefix": "203.0.113.0/24",
    "origin_as": 65001,
    "max_length": 24
}

# BGP ROUTE ORIGIN VALIDATION
# =====================================================
def validate_route(route):

    announced = ipaddress.ip_network(route.prefix)
    authorized = ipaddress.ip_network(ROA["prefix"])

    if not announced.subnet_of(authorized):
        return "NotFound"

    if (announced.prefixlen <= ROA["max_length"]
            and route.origin_as == ROA["origin_as"]):
        return "Valid"

    return "Invalid"

# DISPLAY ROUTING TABLE
# =====================================================
def display_routes(routes):

    print("\nBGP ROUTING TABLE")
    print("-" * 90)

    print(f"{'Prefix':<22} {'Origin AS':<12} "
          f"{'AS_PATH':<22} {'LocalPref':<12} {'Source'}")

    print("-" * 90)

    for r in routes:
        print(
            f"{r.prefix:<22} "
            f"{r.origin_as:<12} "
            f"{str(r.as_path):<22} "
            f"{r.local_pref:<12} "
            f"{r.source}"
        )

    print("-" * 90)

# SIMPLIFIED BGP BEST PATH SELECTION
# =====================================================
def select_best_route(routes):

    if not routes:
        return None

    # Simplified selection:
    # 1. Highest Local Preference
    # 2. Shortest AS_PATH
    # 3. Lowest Origin AS as deterministic tie-breaker

    return max(
        routes,
        key=lambda r: (
            r.local_pref,
            -len(r.as_path),
            -r.origin_as
        )
    )

# LONGEST PREFIX MATCH
# =====================================================
def longest_prefix_match(routes, destination_ip):

    ip = ipaddress.ip_address(destination_ip)

    matching_routes = [
        r for r in routes
        if ip in ipaddress.ip_network(r.prefix)
    ]

    if not matching_routes:
        return None

    return max(
        matching_routes,
        key=lambda r: ipaddress.ip_network(r.prefix).prefixlen
    )

# EXPERIMENT 1: NORMAL BGP ROUTING
# =====================================================
def experiment_1():
    print("\n" + "=" * 70)
    print("EXPERIMENT 1: NORMAL BGP ROUTING")
    print("=" * 70)

    routes = [
        Route(
            LEGITIMATE_PREFIX,
            LEGITIMATE_AS,
            (65002, 65001),
            100,
            "Legitimate Network"
        )
    ]

    display_routes(routes)
    best = select_best_route(routes)

    print("\nSelected Route:")
    print(best)
    print("\nRPKI Status:", validate_route(best))
    return routes


# EXPERIMENT 2: BGP PREFIX HIJACKING
# =====================================================
def experiment_2():
    print("\n" + "=" * 70)
    print("EXPERIMENT 2: BGP PREFIX HIJACKING")
    print("=" * 70)

    routes = [
        Route(
            LEGITIMATE_PREFIX,
            LEGITIMATE_AS,
            (65002, 65001),
            100,
            "Legitimate Network"
        ),

        Route(
            LEGITIMATE_PREFIX,
            ATTACKER_AS,
            (65099,),
            200,
            "Simulated Attacker"
        )
    ]

    display_routes(routes)

    print("\nRPKI Validation:")

    for r in routes:
        print(
            r.source,
            "=>",
            validate_route(r)
        )

    best = select_best_route(routes)

    print("\nSelected Route:")
    print(best)
    print("\nResult:")

    if best.origin_as == ATTACKER_AS:
        print("WARNING: Unauthorized route selected!")
        print("BGP HIJACKING SIMULATION SUCCESSFUL")

    return routes

# EXPERIMENT 3: SUBPREFIX HIJACKING
# =====================================================
def experiment_3():

    print("\n" + "=" * 70)
    print("EXPERIMENT 3: SUBPREFIX HIJACKING")
    print("=" * 70)

    routes = [
        Route(
            LEGITIMATE_PREFIX,
            LEGITIMATE_AS,
            (65002, 65001),
            100,
            "Legitimate Network"
        ),

        Route(
            ATTACKER_SUBPREFIX,
            ATTACKER_AS,
            (65099,),
            200,
            "Simulated Attacker"
        )
    ]

    display_routes(routes)

    print("\nRPKI Validation:")

    for r in routes:
        print(
            r.prefix,
            r.source,
            "=>",
            validate_route(r)
        )

    # Test two destination addresses

    test_ips = [
        "203.0.113.10",
        "203.0.113.200"
    ]

    print("\nLongest Prefix Match Results:")

    for ip in test_ips:

        best = longest_prefix_match(routes, ip)

        print(f"\nDestination IP: {ip}")

        if best:
            print("Selected Prefix:", best.prefix)
            print("Selected AS:", best.origin_as)
            print("Source:", best.source)

# EXPERIMENT 4: RPKI / ROV PROTECTION
# =====================================================
def experiment_4():

    print("\n" + "=" * 70)
    print("EXPERIMENT 4: RPKI / ROV PROTECTION")
    print("=" * 70)

    routes = [
        Route(
            LEGITIMATE_PREFIX,
            LEGITIMATE_AS,
            (65002, 65001),
            100,
            "Legitimate Network"
        ),

        Route(
            LEGITIMATE_PREFIX,
            ATTACKER_AS,
            (65099,),
            200,
            "Simulated Attacker"
        )
    ]

    display_routes(routes)

    # Apply Route Origin Validation

    accepted_routes = []

    print("\nROV Filtering Results:")

    for r in routes:

        status = validate_route(r)

        print(
            f"{r.source:<22} "
            f"RPKI Status: {status}"
        )

        if status != "Invalid":
            accepted_routes.append(r)

        else:
            print("Route REJECTED by ROV policy!")

    best = select_best_route(accepted_routes)

    print("\nRouting Table After ROV:")

    display_routes(accepted_routes)

    print("\nFinal Selected Route:")

    if best:
        print(best)
        print("\nProtection Result: Legitimate route selected.")

    else:
        print("No valid route available.")

# MAIN PROGRAM
# =====================================================
def main():

    print("=" * 70)
    print("BGP HIJACKING AND ROUTING SECURITY EXPERIMENT")
    print("=" * 70)

    experiment_1()

    experiment_2()

    experiment_3()

    experiment_4()

    print("\n" + "=" * 70)
    print("ALL EXPERIMENTS COMPLETED")
    print("=" * 70)

if __name__ == "__main__":
    main()
