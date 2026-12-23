import React from 'react';
import useCounter from './Custom_hook_file';

const Usecustom_hook = () => {

    const { count, increase, decrease } = useCounter();

    return (
        <div>
            <h2>Count: {count}</h2>

            <button onClick={increase}>Increase</button>
            <button onClick={decrease}>Decrease</button>
        </div>
    );
};

export default Usecustom_hook;