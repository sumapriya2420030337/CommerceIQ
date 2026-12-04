
import { useState } from "react";

import ChatWindow from "./components/ChatWindow";
import OrderCard from "./components/OrderCard";
import EvidencePanel from "./components/EvidencePanel";
import ApprovalCard from "./components/ApprovalCard";

import "./App.css";


function App() {

    const [input, setInput] = useState("");

    const [messages, setMessages] = useState([

        {
            role: "assistant",
            text: "Hello! Welcome to CommerceIQ. How can I help you today?"
        }

    ]);

    const [order, setOrder] = useState(null);

    const [evidence, setEvidence] = useState(null);

    const [approvalStatus, setApprovalStatus] =
        useState("pending");

    const [showApproval, setShowApproval] =
        useState(false);

    const [loading, setLoading] = useState(false);

    const [requestId, setRequestId] = useState(null);

    const [error, setError] = useState("");


    // SEND MESSAGE TO JAVA BACKEND

    async function handleSend() {

        if (!input.trim() || loading) return;

        const message = input.trim();

        setMessages(previous => [

            ...previous,

            {
                role: "user",
                text: message
            }

        ]);

        setInput("");

        setLoading(true);

        setError("");

        try {

            // CALL SPRING BOOT API

            const response = await fetch(
                "http://localhost:8080/api/chat",
                {

                    method: "POST",

                    headers: {

                        "Content-Type": "application/json"

                    },

                    body: JSON.stringify({

                        message: message

                    })

                }
            );


            if (!response.ok) {

                const errorData = await response.json();

                throw new Error(
                    errorData.detail ||
                    errorData.message ||
                    `Backend error: ${response.status}`
                );

            }


            // READ JAVA RESPONSE

            const data = await response.json();


            // SAVE REQUEST ID

            setRequestId(data.requestId);


            // UPDATE ORDER DETAILS

            setOrder(data.order);


            // UPDATE POLICY EVIDENCE

            setEvidence(data.evidence);


            // UPDATE APPROVAL STATE

            setApprovalStatus(
                data.approvalStatus || "pending"
            );

            setShowApproval(
                data.approvalStatus === "pending"
            );


            // DISPLAY AI RESPONSE

            setMessages(previous => [

                ...previous,

                {

                    role: "assistant",

                    text: data.answer

                }

            ]);

        }

        catch (error) {

            setError(error.message);

            setMessages(previous => [

                ...previous,

                {

                    role: "assistant",

                    text: "Sorry, I couldn't connect to the backend. Please try again."

                }

            ]);

        }

        finally {

            setLoading(false);

        }

    }


    // FRONTEND DEMO APPROVAL ACTIONS

    function handleApprove() {

        setApprovalStatus("approved");

        setShowApproval(false);

        setMessages(previous => [

            ...previous,

            {
                role: "assistant",
                text: "The proposal is approved in the frontend demonstration."
            }

        ]);

    }


    function handleReject() {

        setApprovalStatus("rejected");

        setShowApproval(false);

        setMessages(previous => [

            ...previous,

            {
                role: "assistant",
                text: "The proposal is rejected in the frontend demonstration."
            }

        ]);

    }


    return (

        <div className="app-container">

            <header className="app-header">

                <div className="brand">

                    <div className="brand-icon">
                        C
                    </div>

                    <div>

                        <h1>CommerceIQ</h1>

                        <p>AI Customer Support</p>

                    </div>

                </div>

                <span className="header-status">
                    ● System Online
                </span>

            </header>


            <main className="dashboard">

                <section className="main-chat">

                    <ChatWindow

                        messages={messages}

                        input={input}

                        setInput={setInput}

                        onSend={handleSend}

                        loading={loading}

                    />

                    {error && (

                        <p style={{ color: "red", padding: "10px" }}>
                            {error}
                        </p>

                    )}

                    {requestId && (

                        <p style={{
                            fontSize: "11px",
                            color: "#64748b",
                            padding: "0 15px"
                        }}>

                            Request ID: {requestId}

                        </p>

                    )}

                </section>


                <aside className="side-panel">

                    <div className="panel-heading">

                        <h2>Order & Policy Details</h2>

                        <p>Backend-provided information</p>

                    </div>


                    <OrderCard order={order} />


                    <EvidencePanel evidence={evidence} />


                    {showApproval && (

                        <ApprovalCard

                            status={approvalStatus}

                            onApprove={handleApprove}

                            onReject={handleReject}

                        />

                    )}

                </aside>

            </main>

        </div>

    );

}

export default App;
