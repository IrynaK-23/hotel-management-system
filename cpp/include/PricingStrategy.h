#ifndef PRICING_STRATEGY_H
#define PRICING_STRATEGY_H

class PricingStrategy {
public:
    virtual double calculate(double price) const = 0;
    virtual ~PricingStrategy() = default;
};

class StandardPricing : public PricingStrategy {
public:
    double calculate(double price) const override {
        return price;
    }
};

class WeekendPricing : public PricingStrategy {
public:
    double calculate(double price) const override {
        return price * 1.2;
    }
};

class SeasonalPricing : public PricingStrategy {
public:
    double calculate(double price) const override {
        return price * 1.3;
    }
};

class CombinedPricing : public PricingStrategy {
public:
    double calculate(double price) const override {
        WeekendPricing weekend;
        SeasonalPricing seasonal;

        return seasonal.calculate(
            weekend.calculate(price)
        );
    }
};

#endif
