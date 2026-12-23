import React, { useState, useMemo } from "react";

function App() {
  const [count, setCount] = useState(0);
  const [item, setItem] = useState(10);

  const multiCountMemo = useMemo(() => {
    console.log("Calculating...");

    return item * 5;
  }, [item]);

  return (
    <div>
      <h1>useMemo Hook in React</h1>

      <h2>Count: {count}</h2>
      <h2>Item: {item}</h2>
      <h2>Result: {multiCountMemo}</h2>

      <button onClick={() => setCount((c) => c + 1)}>Update Count</button>

      <button onClick={() => setItem((i) => i * 10)}>Update Item</button>
    </div>
  );
}

export default App;
