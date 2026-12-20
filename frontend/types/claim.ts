
export type ClaimStatus =
    | "Pending"
    | "Approved"
    | "Rejected";

export interface Claim {
    claim_id: number;
    customer_name: string;
    amount: number;
    status: ClaimStatus;
    note?: string;
}

export function formatClaim(claim: Claim): string {
    return `${claim.customer_name} - ₹${claim.amount} - ${claim.status}`;
}
