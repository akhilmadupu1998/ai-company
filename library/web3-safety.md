---
name: web3-safety
roles: devops-security
use-when: blockchain, tokens or prediction markets
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## Smart Contract & AMM Security
- Enforce Checks-Effects-Interactions (CEI) order and `nonReentrant` on state-changing entrypoints; use `SafeERC20` for all token transfers.
- Gate privileged paths with `Ownable2Step` (explicit ownership acceptance) and include a tested emergency `pause()`.
- Never compute share math from raw `token.balanceOf(address(this))` (vulnerable to donation/inflation); track internal `_totalAssets` and measure `balAfter - balBefore` on deposits.
- Avoid spot prices (flash-loan manipulable); use TWAPs (e.g., Uniswap V3 `observe` over 1800s / 30 min) and `FullMath.mulDiv` for overflow-safe reserve math.
- Require caller-supplied `amountOutMin` and `block.timestamp <= deadline` on every swap.
- Run free checks locally: `slither . --exclude-dependencies`, `echidna . --contract YourAMM --config echidna.yaml`, `forge test --fuzz-runs 10000`.
## EVM Token Decimals
- Never hardcode token decimals (e.g., `1_000_000` for stablecoins); query `decimals()` at runtime and cache by `(chain_id, token_address)`, not symbol.
- Re-query `decimals()` after bridging or wrapping. If the call fails, stop and look it up from the issuer; never assume 18, because a wrong guess misprices by huge factors.
- Use exact math (`Decimal` in Python, `BigInt`/`formatUnits` in JS/TS, or WAD 18-decimal normalization in Solidity) instead of floats.
- Quick CLI check: `cast call <token_address> "decimals()(uint8)" --rpc-url <rpc>`.
## Ethereum Hashing in JS/TS
- Never use Node's `crypto.createHash('sha3-256')` for Ethereum; it implements NIST SHA3, which silently produces different hashes than Keccak-256.
- Use Keccak-aware helpers from `ethers` (`keccak256`, `id`, `solidityPackedKeccak256`), `viem` (`keccak256`), or `web3.js` (`web3.utils.keccak256`) for selectors and event topics.
- Derive mapping storage slots with `keccak256(AbiCoder.defaultAbiCoder().encode(['address', 'uint256'], [key, slot]))` and addresses from uncompressed pubkeys via `'0x' + keccak256(pubkey.slice(1)).slice(-40)`.
- Audit codebases for accidental NIST SHA3 usage: `grep -rn "createHash.*sha3" --include="*.ts" --include="*.js" --exclude-dir=node_modules .`.
## Prediction Market Signals & Risk
- Treat market-implied probabilities as informational inputs, not objective truth or investment advice; remove buy/sell/hold/size recommendations and keep manual decision points explicit.
- Record probabilities with timestamps and source links, then evaluate liquidity, spread, market age, trader concentration, resolution authority, and geography/account restrictions.
- Cross-check market signals against non-market sources (filings, news, polls, internal KPIs) before deciding if a signal is usable, weak, or unsuitable.
- Use signals for research context, dashboards, threshold alerts, or scenario planning rather than automated trading.
- Keep private keys, seed phrases, and venue API keys out of logs and docs; default to read-only scopes and require circuit breakers, spend limits, dry runs, and human approval before adding execution.
- Label public vs. private data separately, redact private sources in public artifacts, and flag betting/derivatives/securities/commodities ambiguity for legal review.
## Check before done
- Every AMM/vault entrypoint uses `nonReentrant`, CEI ordering, `SafeERC20`, internal asset accounting, TWAP oracles, `amountOutMin`, and `deadline`.
- Slither, Echidna and `forge test` pass without critical findings. Clean tools don't replace an outside audit before real money is held.
- Token math queries `decimals()` at runtime, caches by `(chain_id, token_address)`, and uses exact `Decimal`/`BigInt` types.
- Zero `createHash('sha3-256')` calls exist in JS/TS Ethereum hashing paths.
- Prediction-market outputs state they are informational only, cite timestamps/sources/liquidity caveats, and expose no secrets or unapproved execution paths.
