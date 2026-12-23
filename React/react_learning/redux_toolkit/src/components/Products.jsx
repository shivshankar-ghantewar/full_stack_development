import React from 'react'

import { useDispatch } from 'react-redux'

import { addToCart } from '../features/cartSlice'


const Products = () => {

    const dispatch = useDispatch()

    const products = [
        {
            id: 1,
            name: 'Laptop',
            price: 55000
        },
        {
            id: 2,
            name: 'Mobile',
            price: 25000
        },
        {
            id: 3,
            name: 'Headphones',
            price: 2000
        }
    ]

    return (

        <div>

            <h2>Our Products</h2>

            {products.map(product => (

                <div key={product.id}>

                    <h3>{product.name}</h3>

                    <p>Price: ₹{product.price}</p>

                    <button
                        onClick={() => dispatch(addToCart(product))}
                    >
                        Add to Cart
                    </button>

                    <hr />

                </div>

            ))}

        </div>
    )
}

export default Products