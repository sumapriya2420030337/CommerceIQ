
function ApprovalCard({ status, onApprove, onReject }) {

    return (

        <div className="approval-card">

            <div className="section-heading">

                <h3>Refund Approval</h3>

                <span className={`approval-status ${status}`}>
                    {status.toUpperCase()}
                </span>

            </div>

            {status === "pending" && (

                <>

                    <p>
                        A refund proposal is waiting for
                        human approval.
                    </p>

                    <div className="approval-actions">

                        <button
                            className="approve-btn"
                            onClick={onApprove}
                        >
                            Approve
                        </button>

                        <button
                            className="reject-btn"
                            onClick={onReject}
                        >
                            Reject
                        </button>

                    </div>

                </>

            )}

            {status === "approved" && (

                <p>
                    Refund proposal approved successfully.
                </p>

            )}

            {status === "rejected" && (

                <p>
                    Refund proposal rejected.
                </p>

            )}

        </div>

    );

}

export default ApprovalCard;
