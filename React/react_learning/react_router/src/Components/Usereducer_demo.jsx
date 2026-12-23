import React, { useReducer } from 'react'

const counterReducer = (state,action) => {
switch(action.type){
    case "Increment":
        return {counter:state.counter + 1}
    case "Decrement":
        return {counter:state.counter - 1}
    case "Incrementby10":
        return {counter:state.counter + 10}
    case "Decrementby10":
        return {counter:state.counter - 10}
    default:
        // reset to initial value
        return state;

}
}
const UseReducer_demo=()=>{
    const[state,dispatch]= useReducer(counterReducer,{counter:0})

    return (
        <div>
            <div>{state.counter}</div>
        <button onClick={()=>dispatch({type:"Increment"})}>increase</button>
        <button onClick={()=>dispatch({type:"Decrement"})}>decrease</button>
        <button onClick={()=>dispatch({type:"Incrementby10"})}>increaseby10</button>
        <button onClick={()=>dispatch({type:"Decrementby10"})}>decreaseby10</button>
        </div>
    )
}


export default UseReducer_demo
