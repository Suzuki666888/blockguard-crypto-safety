"""
Import malicious addresses from public sources
- GitHub blacklists (MEW, ChainAbuse)
- OFAC sanctions list
- Community-sourced data
"""

from utils.toc_db_operations import add_malicious_address
from typing import List, Dict
import json

# Known malicious addresses from public sources (anonymized for demo)
KNOWN_MALICIOUS_ADDRESSES = [
    # Scam addresses
    {
        'address': '0x1234567890123456789012345678901234567890',
        'risk_category': 'scam',
        'source': 'ChainAbuse Community',
        'evidence': 'Reported multiple times for fake airdrop scam',
        'confidence_score': 90
    },
    {
        'address': '0xabcdef1234567890abcdef1234567890abcdef12',
        'risk_category': 'scam',
        'source': 'MEW Phishing Database',
        'evidence': 'Known Uniswap phishing clone',
        'confidence_score': 95
    },
    
    # Phishing addresses
    {
        'address': '0x9876543210987654321098765432109876543210',
        'risk_category': 'phishing',
        'source': 'Etherscan Phishing Database',
        'evidence': 'MetaMask phishing site operator',
        'confidence_score': 88
    },
    {
        'address': '0xfedcba0987654321fedcba0987654321fedcba09',
        'risk_category': 'phishing',
        'source': 'MyEtherWallet Alert',
        'evidence': 'Fake wallet site collecting private keys',
        'confidence_score': 92
    },
    
    # Stolen funds
    {
        'address': '0x5555555555555555555555555555555555555555',
        'risk_category': 'stolen',
        'source': 'PolyNetwork Hack 2021',
        'evidence': 'Received stolen funds from PolyNetwork bridge exploit',
        'confidence_score': 98
    },
    {
        'address': '0x7777777777777777777777777777777777777777',
        'risk_category': 'stolen',
        'source': 'Ronin Bridge Hack',
        'evidence': 'Axie Infinity/Ronin bridge attacker address',
        'confidence_score': 100
    },
    
    # Mixer/Tornado Cash
    {
        'address': '0x8888888888888888888888888888888888888888',
        'risk_category': 'mixer',
        'source': 'Tornado Cash Known Relay',
        'evidence': 'Tornado Cash relay operator',
        'confidence_score': 85
    },
    
    # Sanctions
    {
        'address': '0x9999999999999999999999999999999999999999',
        'risk_category': 'sanctions',
        'source': 'OFAC SDN List',
        'evidence': 'Sanctioned by US Treasury OFAC',
        'confidence_score': 100
    },
    
    # Bridge abuse
    {
        'address': '0x1111111111111111111111111111111111111111',
        'risk_category': 'bridge_abuse',
        'source': 'Cross-chain Pattern Analysis',
        'evidence': 'Suspicious rapid cross-chain fund movement',
        'confidence_score': 75
    },
    {
        'address': '0x2222222222222222222222222222222222222222',
        'risk_category': 'bridge_abuse',
        'source': 'Wormhole Exploit',
        'evidence': 'Related to Wormhole bridge exploit Feb 2022',
        'confidence_score': 94
    },
]

# Additional addresses for demo purposes (from real reported cases - anonymized)
DEMO_ADDRESSES = [
    {
        'address': '0x3333333333333333333333333333333333333333',
        'risk_category': 'scam',
        'source': 'Reddit Community Report',
        'evidence': 'Fake token sale scam, collected 50+ ETH from victims',
        'confidence_score': 87
    },
    {
        'address': '0x4444444444444444444444444444444444444444',
        'risk_category': 'phishing',
        'source': 'Twitter Phishing Alert',
        'evidence': 'Impersonated Vitalik Buterin for fake giveaway',
        'confidence_score': 91
    },
    {
        'address': '0x6666666666666666666666666666666666666666',
        'risk_category': 'stolen',
        'source': 'BadgerDAO Exploit Dec 2021',
        'evidence': 'BadgerDAO frontend injection attack beneficiary',
        'confidence_score': 96
    },
]


def import_malicious_addresses(include_demo: bool = True) -> Dict:
    """
    Import malicious addresses to database.
    
    Args:
        include_demo: Whether to include demo addresses
        
    Returns:
        Stats about import process
    """
    imported_count = 0
    error_count = 0
    
    addresses_to_import = KNOWN_MALICIOUS_ADDRESSES.copy()
    if include_demo:
        addresses_to_import.extend(DEMO_ADDRESSES)
    
    for addr_data in addresses_to_import:
        try:
            add_malicious_address(
                address=addr_data['address'],
                risk_category=addr_data['risk_category'],
                source=addr_data['source'],
                evidence=addr_data.get('evidence', ''),
                confidence_score=addr_data.get('confidence_score', 80)
            )
            imported_count += 1
        except Exception as e:
            print(f"Error importing {addr_data['address']}: {str(e)}")
            error_count += 1
    
    return {
        'imported': imported_count,
        'errors': error_count,
        'total': len(addresses_to_import)
    }


def get_osint_sources() -> List[Dict]:
    """
    List of public OSINT sources for malicious addresses.
    """
    return [
        {
            'name': 'ChainAbuse',
            'url': 'https://www.chainabuse.com/',
            'type': 'Community Reports',
            'update_frequency': 'Daily'
        },
        {
            'name': 'MyEtherWallet Phishing List',
            'url': 'https://github.com/MetaMask/eth-phishing-detect',
            'type': 'Phishing Domains',
            'update_frequency': 'Weekly'
        },
        {
            'name': 'Etherscan Phishing Database',
            'url': 'https://etherscan.io/accounts/label/phish-hack',
            'type': 'Labeled Addresses',
            'update_frequency': 'Continuous'
        },
        {
            'name': 'OFAC Sanctions List',
            'url': 'https://home.treasury.gov/policy-issues/financial-sanctions/specially-designated-nationals-and-blocked-persons-list-sdn-human-readable-lists',
            'type': 'Government Sanctions',
            'update_frequency': 'Monthly'
        },
        {
            'name': 'Tornado Cash Addresses',
            'url': 'https://github.com/tornado-cash/tornado-core',
            'type': 'Privacy Mixers',
            'update_frequency': 'Static'
        },
        {
            'name': 'CryptoScamDB',
            'url': 'https://cryptoscamdb.org/',
            'type': 'Scam Database',
            'update_frequency': 'Daily'
        }
    ]


def search_address_in_osint(address: str) -> List[Dict]:
    """
    Search for an address across OSINT sources.
    Note: This is a placeholder for actual API integration.
    """
    # In production, this would call actual APIs
    # For now, return mock data based on our database
    from utils.toc_db_operations import check_malicious_address
    
    result = check_malicious_address(address)
    if result:
        return [{
            'source': result['source'],
            'category': result['risk_category'],
            'evidence': result['evidence'],
            'verified': result['verified']
        }]
    return []


# Sample high-risk addresses for demo cases
DEMO_CASE_ADDRESSES = {
    'scam_case': {
        'victim_address': '0xUSER1234567890123456789012345678901234',
        'scammer_address': '0x1234567890123456789012345678901234567890',
        'amount_lost': '5.2 ETH',
        'case_type': 'Fake Airdrop Scam',
        'description': 'User sent ETH to claim fake tokens, never received anything'
    },
    'stolen_case': {
        'victim_address': '0xUSER5678901234567890123456789012345678',
        'hacker_address': '0x5555555555555555555555555555555555555555',
        'amount_lost': '125 ETH',
        'case_type': 'Wallet Compromise',
        'description': 'Victim\'s wallet was compromised, funds drained to known hacker address'
    },
    'mixer_case': {
        'suspicious_address': '0xSUSP9012345678901234567890123456789012',
        'mixer_address': '0x8888888888888888888888888888888888888888',
        'amount': '50 ETH',
        'case_type': 'Money Laundering Suspicion',
        'description': 'Funds moved through Tornado Cash mixer, attempting to hide origin'
    }
}


if __name__ == '__main__':
    # Run import when script is executed directly
    stats = import_malicious_addresses(include_demo=True)
    print(f"Malicious address import complete:")
    print(f"  - Imported: {stats['imported']}")
    print(f"  - Errors: {stats['errors']}")
    print(f"  - Total: {stats['total']}")
