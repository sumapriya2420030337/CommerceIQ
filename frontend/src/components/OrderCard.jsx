function OrderCard({ order }) {

    if (!order) {

        return (

            <div className="order-card">

                <h3>Order Details</h3>

                <p>Ask about an order to see its details.</p>

            </div>

        );

    }

    return (

        <div className="order-card">

            <div className="section-heading">

                <h3>Order Details</h3>

                <span className="status-badge">
                    {order.status}
                </span>

            </div>

            <p>
                <strong>Order ID:</strong> {order.id}
            </p>

            <p>
                <strong>Product:</strong> {order.product}
            </p>

        </div>

    );

}

export default OrderCard;