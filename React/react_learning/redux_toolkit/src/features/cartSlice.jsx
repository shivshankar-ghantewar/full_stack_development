import { createSlice } from '@reduxjs/toolkit'

const cartSlice = createSlice({

    name: 'cart',

    initialState: {
        items: []
    },

    reducers: {

        // ADD TO CART
        addToCart: (state, action) => {

            const product = state.items.find(
                item => item.id === action.payload.id
            )

            if (product) {
                product.quantity += 1
            } else {
                state.items.push({
                    ...action.payload,
                    quantity: 1
                })
            }
        },

        // REMOVE FROM CART
        removeFromCart: (state, action) => {

            state.items = state.items.filter(
                item => item.id !== action.payload
            )
        },

        // INCREASE QUANTITY
        increaseQuantity: (state, action) => {

            const product = state.items.find(
                item => item.id === action.payload
            )

            if (product) {
                product.quantity += 1
            }
        },

        // DECREASE QUANTITY
        decreaseQuantity: (state, action) => {

            const product = state.items.find(
                item => item.id === action.payload
            )

            if (product) {
                product.quantity -= 1

                if (product.quantity <= 0) {
                    state.items = state.items.filter(
                        item => item.id !== action.payload
                    )
                }
            }
        },

        // CLEAR CART
        clearCart: (state) => {
            state.items = []
        }

    }
})

export const {
    addToCart,
    removeFromCart,
    increaseQuantity,
    decreaseQuantity,
    clearCart
} = cartSlice.actions

export default cartSlice.reducer