import { cleanup, render, screen } from '@testing-library/react'
import { afterEach, expect, test } from 'vitest'
import App from './App'

afterEach(cleanup)

test('exibe a marca Eco no título principal', () => {
  render(<App />)
  expect(screen.getByRole('heading', { level: 1 }).textContent).toBe('eco.')
})

test('apresenta o slogan no conteúdo principal', () => {
  render(<App />)
  expect(
    screen.getByRole('main').contains(screen.getByText('Toda voz pode ecoar.')),
  ).toBe(true)
})
