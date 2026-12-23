import React from 'react'

import { useDispatch, useSelector } from 'react-redux'

import {
    removeFromCart,
    increaseQuantity,
    decreaseQuantity,
    clearCart
} from '../features/cartSlice'

const Cart = () => {

    const dispatch = useDispatch()

    const cartItems = useSelector(
        state => state.cart.items
    )

    const total = cartItems.reduce(
        (sum, item) => sum + item.price * item.quantity,
        0
    )

    return (

        <div>

            <h2>Shopping Cart</h2>

            {cartItems.length === 0 ? (

                <p>Your cart is empty!</p>

            ) : (

                cartItems.map(item => (

                    <div key={item.id}>

                        <h3>{item.name}</h3>

                        <p>Price: ₹{item.price}</p>

                        <p>Quantity: {item.quantity}</p>

                        <button
                            onClick={() => dispatch(
                                decreaseQuantity(item.id)
                            )}
                        >
                            -
                        </button>

                        <button
                            onClick={() => dispatch(
                                increaseQuantity(item.id)
                            )}
                        >
                            +
                        </button>

                        <button
                            onClick={() => dispatch(
                                removeFromCart(item.id)
                            )}
                        >
                            Remove
                        </button>

                        <p>
                            Subtotal: ₹{item.price * item.quantity}
                        </p>

                        <hr />

                    </div>

                ))

            )}

            <h2>Total: ₹{total}</h2>

            {cartItems.length > 0 && (

                <button onClick={() => dispatch(clearCart())}>
                    Clear Cart
                </button>

            )}

        </div>
    )
}

export default Cart