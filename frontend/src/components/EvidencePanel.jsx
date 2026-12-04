
function EvidencePanel({ evidence }) {

    if (!evidence) return null;

    return (

        <div className="evidence-panel">

            <div className="section-heading">

                <h3>Policy Evidence</h3>

                <span className="evidence-label">
                    Retrieved Source
                </span>

            </div>

            <div className="evidence-content">

                <p>{evidence.text}</p>

            </div>

            <div className="source-info">

                <span>
                    Source: {evidence.source}
                </span>

                <span>
                    Section: {evidence.section}
                </span>

            </div>

        </div>

    );

}

export default EvidencePanel;
