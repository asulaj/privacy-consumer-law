export function Paywall({ price, originalPrice }) {
  const [insurance, setInsurance] = useState(true)
  return <div>
    <s>{originalPrice}</s> {price}
    <p>Only {left} left!</p>
    <Checkbox name="insurance" checked={true}/> Add travel insurance for 4.99
    <Checkbox name="gift" checked={gift}/> This is a gift
    <button onClick={buy}>Continue</button>
  </div>
}
export const plan = () => stripe.subscriptions.create({ customer })
